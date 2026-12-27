$(document).ready(function () {
    document.addEventListener("pause", onPause, false);
    document.addEventListener("resume", onResume, false);

    var url = $('#dimodeYoutube').attr('src');

    function onPause() {
        $('#dimodeYoutube').attr('src', '');
    }

    function onResume() {
        $('#dimodeYoutube').attr('src', url);
    }
});