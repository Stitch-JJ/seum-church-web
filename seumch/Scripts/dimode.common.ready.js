/// <reference path="../Scripts/dimode.common.library.js" />
$(document).ready(function () {
    if (!dimodeLib.isNullOrEmpty($.cookie('bandMessage'))) {
        // 밴드 쿠키 메시지를 띄웁니다.
        var bandMessage = $.cookie('bandMessage');
        var msg = JSON.parse(bandMessage);
        dimodeLib.bandMessage(msg.type, msg.text, msg.time);
        $.cookie('bandMessage', null, { expires: -1, path: '/' });
    }

    $(document).on('mousedown', '.readonly', function (e) {
        // 이 함수는 readonly라는 클래스를 가진 요소를 클릭 시 변화가 없게 처리합니다.
        e.preventDefault();
        this.blur();
        window.focus();
    });

    $(document).on('focus', 'input.date', function () {
        $(this).datepicker({
            dateFormat: 'yy-mm-dd',
            closeText: '닫기',
            prevText: '이전달',
            nextText: '다음달',
            currentText: '오늘',
            monthNames: ['1월', '2월', '3월', '4월', '5월', '6월', '7월', '8월', '9월', '10월', '11월', '12월'],
            monthNamesShort: ['1월', '2월', '3월', '4월', '5월', '6월', '7월', '8월', '9월', '10월', '11월', '12월'],
            dayNames: ['일', '월', '화', '수', '목', '금', '토'],
            dayNamesShort: ['일', '월', '화', '수', '목', '금', '토'],
            dayNamesMin: ['일', '월', '화', '수', '목', '금', '토'],
            weekHeader: 'Wk',
            firstDay: 0,
            isRTL: false,
            duration: 200,
            showAnim: 'show',
            showMonthAfterYear: true,
            yearSuffix: '년',
            showOtherMonths: true,
            selectOtherMonths: true,
            onChangeMonthYear: function (year, month, inst) { },
            beforeShow: function (input, inst) { },
            onSelect: function (dateText, inst) { }
        });
    });

    $(document).on('click', '#bandMessage #bandMessageWrapper', function () {
        $(this).find('.message').removeClass('show').hide();
    });

	if (!window._cordovaNative) {
    	$(document).on('click', 'a[data-href]', function () {
	      dimodeLib.openPop($(this).data('href'), $(this).data('target'));
    	});
    }

    //앱에서 접속했을 때 자동 로그인 처리
    if (window.localStorage !== null && window._cordovaNative !== null) {
        var loginInfo = window.localStorage.getItem("DimodeCMS_Login_Info");
        if (loginInfo !== null && loginInfo != "") {
            $.ajax({
                type: 'POST',
                url: '/api/autoLogin',
                data: { 'cookie': loginInfo },
                dataType: 'html',
                success: function (msg) {
                    if (msg == "success") {
                        window.localStorage.setItem("DimodeCMS_Login_Info", $.cookie("DimodeCMS_Login_Info"));
                        location.href = "/";
                    }
                }
            });
        }
    }
});

// (2026-11-09) 게시판 "영상 자동 등록" 확인 — 게시판 기본 설정에서 유튜브/비메오를 켠 게시판이 있으면 새 영상을 글로 등록
//   · 페이지를 다 그린 뒤 조용히 요청 (화면 표시를 늦추지 않음, jQuery 없이 동작)
//   · 같은 브라우저는 10분에 한 번만, 설정한 게시판이 없는 사이트면 1시간에 한 번만 물어봄
//   · 서버도 게시판별로 5~30분 간격을 따로 지키므로 접속자가 많아도 유튜브·비메오 요청은 늘지 않음
(function () {
    try {
        if (!window.XMLHttpRequest || !window.localStorage || !window.JSON) return;
        var KEY = 'dm_video_sync_next';
        var next = parseInt(window.localStorage.getItem(KEY) || '0', 10);
        if (next && Date.now() < next) return;

        var run = function () {
            try {
                var xhr = new XMLHttpRequest();
                xhr.open('GET', '/API/VideoSyncAuto', true);
                xhr.timeout = 60000;
                xhr.onreadystatechange = function () {
                    if (xhr.readyState !== 4) return;
                    var wait = 2 * 60 * 1000;                          // 실패하면 2분 뒤 다시
                    if (xhr.status === 200) {
                        wait = 10 * 60 * 1000;
                        try {
                            var d = JSON.parse(xhr.responseText);
                            if (d && d.none) wait = 60 * 60 * 1000;     // 설정한 게시판 없음
                        } catch (e) { }
                    }
                    try { window.localStorage.setItem(KEY, String(Date.now() + wait)); } catch (e) { }
                };
                xhr.send();
            } catch (e) { }
        };

        if (document.readyState === 'complete') setTimeout(run, 2000);
        else window.addEventListener('load', function () { setTimeout(run, 2000); });
    } catch (e) { }
})();
