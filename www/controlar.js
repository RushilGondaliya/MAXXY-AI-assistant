$(document).ready(function() {

    // Expose DisplayMessage to Python Eel
    eel.expose(DisplayMessage);
    function DisplayMessage(message) {
        if (!message) return;
        $(".siri-message").text(message);
        console.log("Assistant Display:", message);
    }

    // Expose ShowHood to Python Eel
    eel.expose(ShowHood);
    function ShowHood() {
        $("#Oval").attr("hidden", false);
        $("#Siriwave").attr("hidden", true);
    }

});
