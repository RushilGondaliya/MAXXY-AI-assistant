$(document).ready(function() {

    // -------------------------------------------------------------
    // 1. Authentication & Session Validation
    // -------------------------------------------------------------
    const storedUser = localStorage.getItem("maxxy_user");
    let currentUser = null;

    if (!storedUser) {
        // Redirect to login if user not authenticated
        window.location.href = "login.html";
        return;
    } else {
        try {
            currentUser = JSON.parse(storedUser);
            const displayName = currentUser.name || currentUser.email.split("@")[0];
            $("#userNameBadge").text(displayName);
            $("#profileNameDisplay").text(displayName);
            $("#profileEmailDisplay").text(currentUser.email);
        } catch (e) {
            console.error("Session parse error:", e);
            localStorage.removeItem("maxxy_user");
            window.location.href = "login.html";
            return;
        }
    }

    // Logout Functionality
    function performLogout() {
        localStorage.removeItem("maxxy_user");
        window.location.href = "login.html";
    }

    $("#topLogoutBtn, #modalLogoutBtn").click(function() {
        performLogout();
    });


    // -------------------------------------------------------------
    // 2. SiriWave Setup
    // -------------------------------------------------------------
    let siriWave = null;
    const siriContainer = document.getElementById("siri-container");
    if (siriContainer) {
        try {
            siriWave = new SiriWave({
                container: siriContainer,
                width: 640,
                height: 200,
                style: "ios9",
                amplitude: 1,
                speed: 0.1,
                autostart: true
            });
        } catch (e) {
            console.log("SiriWave initialization note:", e);
        }
    }


    // -------------------------------------------------------------
    // 3. Chat Helper Functions
    // -------------------------------------------------------------
    function appendChatMessage(sender, text, isUser = false) {
        const bubbleClass = isUser ? "user" : "assistant";
        const senderColor = isUser ? "text-light" : "text-info";
        const html = `
            <div class="chat-bubble ${bubbleClass} animate__animated animate__fadeInUp animate__faster">
                <div class="sender-label ${senderColor}">${sender}</div>
                <div>${text}</div>
            </div>
        `;
        $("#chatHistoryContainer").append(html);
        const container = document.getElementById("chatHistoryContainer");
        if (container) {
            container.scrollTop = container.scrollHeight;
        }
    }


    // -------------------------------------------------------------
    // 4. Command Execution (Voice & Text)
    // -------------------------------------------------------------
    async function executeTextCommand(commandText) {
        const query = (commandText || "").trim();
        if (!query) return;

        // Clear input fields
        $("#chatbox").val("");
        $("#drawerChatInput").val("");

        // Add user command to chat drawer
        appendChatMessage(currentUser ? currentUser.name : "You", query, true);

        // Switch UI to active/processing state
        $("#Oval").attr("hidden", true);
        $("#Siriwave").attr("hidden", false);
        $(".siri-message").text('Processing: "' + query + '"');

        try {
            // Call Python unified command processor
            const response = await eel.processCommand(query)();
            if (response) {
                appendChatMessage("MAXXY", response, false);
            }
        } catch (err) {
            console.error("Command Execution Error:", err);
            appendChatMessage("MAXXY", "Sorry, an error occurred while executing that command.", false);
        } finally {
            $("#Oval").attr("hidden", false);
            $("#Siriwave").attr("hidden", true);
        }
    }

    // A. Main Input Box Enter key
    $("#chatbox").keypress(function(e) {
        if (e.which === 13) {
            e.preventDefault();
            const text = $(this).val();
            executeTextCommand(text);
        }
    });

    // B. Main Send Button Click
    $("#sendbtn").click(function() {
        const text = $("#chatbox").val();
        executeTextCommand(text);
    });

    // C. Drawer Input Enter key
    $("#drawerChatInput").keypress(function(e) {
        if (e.which === 13) {
            e.preventDefault();
            const text = $(this).val();
            executeTextCommand(text);
        }
    });

    // D. Drawer Send Button Click
    $("#drawerSendBtn").click(function() {
        const text = $("#drawerChatInput").val();
        executeTextCommand(text);
    });

    // E. Quick Prompt Chips Click
    $(document).on("click", ".quick-chip", function() {
        const cmd = $(this).data("cmd");
        executeTextCommand(cmd);
    });

    // F. Microphone Voice Command Click (FIXED: Calls eel.allcommands())
    $("#micbtn").click(async function() {
        $("#Oval").attr("hidden", true);
        $("#Siriwave").attr("hidden", false);
        $(".siri-message").text("Listening for your voice...");

        try {
            const result = await eel.allcommands()();
            if (result) {
                appendChatMessage("MAXXY", result, false);
            }
        } catch (err) {
            console.error("Microphone execution error:", err);
        } finally {
            $("#Oval").attr("hidden", false);
            $("#Siriwave").attr("hidden", true);
        }
    });

    // Cancel / Stop button on Siriwave
    $("#stopListeningBtn").click(function() {
        $("#Oval").attr("hidden", false);
        $("#Siriwave").attr("hidden", true);
    });


    // -------------------------------------------------------------
    // 5. Settings: Feature 1 - Voice & Speech
    // -------------------------------------------------------------
    $("#settingVoiceRate").on("input", function() {
        const val = $(this).val();
        $("#rateValueDisplay").text(val + " wpm");
    });

    $("#btnTestVoice").click(async function() {
        const voiceIdx = $("#settingVoiceSelect").val();
        const rate = $("#settingVoiceRate").val();
        $(this).prop("disabled", true).html('<span class="spinner-border spinner-border-sm me-1"></span> Testing...');
        
        try {
            await eel.test_voice_sample(voiceIdx, rate)();
        } catch (e) {
            console.error("Voice test error:", e);
        } finally {
            $("#btnTestVoice").prop("disabled", false).html('<i class="bi bi-play-circle me-1"></i> Test Voice Sample');
        }
    });

    $("#btnSaveVoiceSettings").click(async function() {
        const voiceIdx = $("#settingVoiceSelect").val();
        const rate = $("#settingVoiceRate").val();
        const alertBox = $("#voiceAlertBox");

        try {
            const res = await eel.set_voice_settings(voiceIdx, rate)();
            alertBox.removeClass("text-danger").addClass("text-success").text(res.message || "Settings applied!").show();
            setTimeout(() => alertBox.fadeOut(), 3000);
        } catch (e) {
            alertBox.removeClass("text-success").addClass("text-danger").text("Error applying settings: " + e).show();
        }
    });


    // -------------------------------------------------------------
    // 6. Settings: Feature 2 - Custom Shortcuts (SQLite3)
    // -------------------------------------------------------------
    async function loadShortcuts() {
        try {
            const data = await eel.get_db_commands()();
            const webList = $("#webCommandsList");
            const sysList = $("#sysCommandsList");

            webList.empty();
            sysList.empty();

            if (data.web_commands && data.web_commands.length > 0) {
                data.web_commands.forEach(cmd => {
                    webList.append(`
                        <div class="shortcut-item">
                            <div>
                                <span class="fw-bold text-light">${cmd.name}</span>
                                <div class="text-secondary" style="font-size: 11px;">${cmd.url}</div>
                            </div>
                            <button class="btn btn-sm btn-link text-danger p-0 delete-cmd-btn" data-type="web" data-id="${cmd.id}" title="Delete">
                                <i class="bi bi-trash"></i>
                            </button>
                        </div>
                    `);
                });
            } else {
                webList.html('<div class="text-secondary small p-2">No web shortcuts yet.</div>');
            }

            if (data.sys_commands && data.sys_commands.length > 0) {
                data.sys_commands.forEach(cmd => {
                    sysList.append(`
                        <div class="shortcut-item">
                            <div>
                                <span class="fw-bold text-light">${cmd.name}</span>
                                <div class="text-secondary" style="font-size: 11px;">${cmd.path}</div>
                            </div>
                            <button class="btn btn-sm btn-link text-danger p-0 delete-cmd-btn" data-type="sys" data-id="${cmd.id}" title="Delete">
                                <i class="bi bi-trash"></i>
                            </button>
                        </div>
                    `);
                });
            } else {
                sysList.html('<div class="text-secondary small p-2">No system shortcuts yet.</div>');
            }
        } catch (e) {
            console.error("Error loading shortcuts:", e);
        }
    }

    // Refresh shortcuts button
    $("#btnRefreshShortcuts, #shortcuts-tab").click(function() {
        loadShortcuts();
    });

    // Add new shortcut
    $("#btnAddShortcut").click(async function() {
        const type = $("#newCmdType").val();
        const name = $("#newCmdName").val().trim();
        const target = $("#newCmdTarget").val().trim();
        const alertBox = $("#shortcutAlertBox");

        if (!name || !target) {
            alertBox.removeClass("text-success").addClass("text-danger").text("Please provide both name and target path/url.").show();
            return;
        }

        try {
            const res = await eel.add_db_command(type, name, target)();
            if (res.status === "success") {
                alertBox.removeClass("text-danger").addClass("text-success").text(res.message).show();
                $("#newCmdName").val("");
                $("#newCmdTarget").val("");
                loadShortcuts();
                setTimeout(() => alertBox.fadeOut(), 3000);
            } else {
                alertBox.removeClass("text-success").addClass("text-danger").text(res.message).show();
            }
        } catch (e) {
            alertBox.removeClass("text-success").addClass("text-danger").text("Error: " + e).show();
        }
    });

    // Delete shortcut
    $(document).on("click", ".delete-cmd-btn", async function() {
        const type = $(this).data("type");
        const id = $(this).data("id");
        try {
            await eel.delete_db_command(type, id)();
            loadShortcuts();
        } catch (e) {
            console.error("Delete error:", e);
        }
    });

    // Initial load of shortcuts when modal is opened
    $('#settingsModal').on('show.bs.modal', function () {
        loadShortcuts();
    });

});
