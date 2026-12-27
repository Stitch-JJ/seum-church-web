/// <reference path="../../../Scripts/dimode.common.library.js" />
(function ($) {
    $(document).ready(function () {
        autolink($('.board-theme .theme-detail .detail-content'));

        $(document).on('mouseenter mouseleave', '#dimodeBoard.board-detail .board-share .vote-btn', function (event) {
            var selected = $(this).hasClass('voted-ico');
            var active = event.type === 'mouseenter' ? !selected : selected;
            $(this).children('i.fa-heart, i.fa-heart-o').toggleClass('fa-heart', active).toggleClass('fa-heart-o', !active)
                .toggleClass('hvr-pulse', event.type === 'mouseenter' && !selected);
        });

        $(document).on('click', '#dimodeBoard.board-detail .board-share .vote-btn', function () {
            if ($(this).closest('.vote[data-vote-protocol="2"]').length) return;
            var documentU = $(this).data('document-u');

            $.ajax({
                url: '/document/vote/' + documentU,
                type: 'POST',
                success: function (res) {
                    if (res === 'success') {
                        dimodeLib.bandMessageCookie('success', '저장하였습니다.');
                        window.location.reload();
                    }
                    else if (res === 'noAuth') {
                        dimodeLib.bandMessage('warning', '권한이 없습니다. 로그인을 해주세요.');
                    }
                    else {
                        dimodeLib.bandMessage('danger', '오류가 있습니다.#1', 0);
                    }
                },
                error: function () {
                    dimodeLib.bandMessage('danger', '오류가 있습니다.#2', 0);
                }
            });
        });

        $(document).on('click', '#dimodeBoard.board-detail .board-share .share-ico', function () {
            if ($(this).hasClass('facebook')) {
                var url = encodeURI(location.href);
                dimodeLib.openPop('http://www.facebook.com/sharer/sharer.php?u=' + url, '_system', 'scrollbars=yes, width=595, height=420');
            }
            else if ($(this).hasClass('twitter')) {
                var url = encodeURI(location.href);
                var title = encodeURI(document.title);
                dimodeLib.openPop('https://twitter.com/intent/tweet?text=' + title + '\r\n' + '&url=' + url, '_system', 'scrollbars=yes, width=595, height=450');
            }
            else if ($(this).hasClass('naver')) {
                var url = encodeURI(location.href);
                var title = encodeURI(document.title);
                dimodeLib.openPop('http://share.naver.com/web/shareView.nhn?url=' + url + '&title=' + title, '_system', 'scrollbars=yes, width=595, height=500');
            }
            else if ($(this).hasClass('google')) {
                var url = encodeURI(location.href);
                dimodeLib.openPop('https://plus.google.com/share?url=' + url, '_system', 'scrollbars=yes, width=595, height=500');
            }
            else if ($(this).hasClass('kakaostory')) {
                var url = encodeURI(location.href);
                dimodeLib.openPop('https://story.kakao.com/s/share?url=' + url, '_system', 'scrollbars=yes, width=595, height=500');
            }
            else if ($(this).hasClass('band')) {
                var url = encodeURIComponent(location.href);
                var body = encodeURIComponent(document.title) + '\n' + url;
                dimodeLib.openPop('http://www.band.us/plugin/share?body=' + body, '_system', 'scrollbars=yes, width=595, height=500');
            }
            else if ($(this).hasClass('kakaotalk')) {
                var kakaoTitle = document.title;
                var $img = $('.detail-content img:first()');
                var imgUrl = '';
                var args = {};

                if (location.pathname) {
                    var arr = location.pathname.split('/');
                    if (arr.length > 2 && arr[1].toLowerCase() === 'board') {
                        kakaoTitle = $('.document-title:first()').text().trim();
                    }
                }

                if ($img.length && $img[0].src)
                    imgUrl = $img[0].src;
                else if ($('#kakaoLink').length)
                    imgUrl = $('#kakaoLink').text();

                args = {
                    kakaoLink: {
                        objectType: 'feed',
                        content: {
                            title: kakaoTitle,
                            imageUrl: imgUrl ? imgUrl : '',
                            link: {
                                webUrl: document.URL,
                                mobileWebUrl: document.URL
                            },
                            description: '',
                            imageHeight: 240
                        }
                    }
                };

                if (window._cordovaNative) {
                    var ref = null;

                    args['type'] = 'kakaoLink';
                    args['key'] = $(this).data('appkey');
                    dimodeLib.openPop('/Mobile/InAppBrowser?paramData=' + JSON.stringify(args), '_system');
                }
                else {
                    Kakao.Link.sendDefault(args.kakaoLink);
                }
            }
        });

        $(document).on('click', '#dimodeBoard.board-detail .show-file button', function () {
            $('#dimodeBoard.board-detail .files-in-detail').removeClass('hide');
            $(this).parent('.show-file').hide();
        });

        $("#tool-print").click(function () {
            $(".detail-top, .document-extended_keys, .detail-content").printThis({
                loadCSS: "/Modules/Board/Content/dimode.board.print.css"
            });
        });
    })
})(jQuery);
// Board option Use_Vote_Guest: authenticated guest-vote protocol.
(function ($) {
    'use strict';
    if (!$) return;
    $(function () {
        $('.vote[data-vote-protocol="2"]').each(function () {
            var $root = $(this);
            if ($root.data('documentVoteReady')) return;
            $root.data('documentVoteReady', true);
            var $button = $root.find('.vote-btn');
            var $message = $root.find('.vote-message');
            var $retry = $root.find('.vote-retry');
            var key = 'dimode:guest-vote:v1:' + $root.attr('data-site') + ':' + $root.attr('data-document-u');
            var proof = '', voted = false, busy = false, ready = false, storageOK = true, cooldownUntil = 0;
            $button.attr('role', 'button').attr('tabindex', '0').attr('aria-disabled', 'true');
            try {
                proof = window.localStorage.getItem(key) || '';
                window.localStorage.setItem(key + ':check', '1');
                window.localStorage.removeItem(key + ':check');
            } catch (e) { storageOK = false; }

            function messageFrom(xhr) {
                var body = xhr && xhr.responseJSON;
                if (!body && xhr && xhr.responseText) {
                    try { body = JSON.parse(xhr.responseText); } catch (ignore) { /* non-JSON IIS error */ }
                }
                return body && body.message ? body.message : '\uC88B\uC544\uC694\uB97C \uD655\uC778\uD558\uC9C0 \uBABB\uD588\uC2B5\uB2C8\uB2E4. \uB2E4\uC2DC \uD655\uC778\uD574\uC8FC\uC138\uC694.';
            }

            function request(action) {
                if (busy || Date.now() < cooldownUntil || (action === 'set' && !ready)) return;
                ready = false;
                $button.attr('aria-disabled', 'true');
                busy = true;
                $button.prop('disabled', true);
                $retry.prop('hidden', true);
                $message.text(action === 'set' ? '\uC800\uC7A5 \uC911\uC785\uB2C8\uB2E4.' : '\uC88B\uC544\uC694\uB97C \uBD88\uB7EC\uC624\uB294 \uC911\uC785\uB2C8\uB2E4.');
                $.ajax({
                    url: $root.attr('data-endpoint'), type: 'POST', dataType: 'json', timeout: 15000,
                    data: {
                        protocol: '2', action: action, moduleU: $root.attr('data-module-u'), documentU: $root.attr('data-document-u'),
                        voted: !voted, proof: proof,
                        __RequestVerificationToken: $root.find('input[name=__RequestVerificationToken]').val()
                    }
                }).done(function (data) {
                    if (!data || data.ok !== true) {
                        $message.text(data && data.message ? data.message : '\uC88B\uC544\uC694\uB97C \uD655\uC778\uD558\uC9C0 \uBABB\uD588\uC2B5\uB2C8\uB2E4.');
                        $retry.prop('hidden', false);
                        return;
                    }
                    voted = data.voted === true;
                    // Preserve an anonymous receipt when the same browser signs in.
                    if (data.guest) {
                        proof = data.proof || '';
                        try {
                            if (proof) window.localStorage.setItem(key, proof);
                            else window.localStorage.removeItem(key);
                        } catch (e) { storageOK = false; }
                    }
                    $root.find('.voteCnt').text(data.count);
                    $button.attr('aria-pressed', String(voted));
                    $button.toggleClass('voted-ico', voted).toggleClass('vote-ico', !voted);
                    $root.toggleClass('voted', voted);
                    $button.find('i.fa-heart, i.fa-heart-o').toggleClass('fa-heart', voted).toggleClass('fa-heart-o', !voted);
                    if (data.guest && !storageOK) {
                        $message.text('\uBE0C\uB77C\uC6B0\uC800 \uC800\uC7A5 \uAE30\uB2A5\uC744 \uD5C8\uC6A9\uD55C \uD6C4 \uC0C8\uB85C\uACE0\uCE68\uD574\uC8FC\uC138\uC694.');
                        return;
                    }
                    ready = true;
                    $button.attr('aria-disabled', 'false').prop('disabled', false);
                    $message.text(action === 'set' ? (voted ? '\uC88B\uC544\uC694\uB97C \uB20C\uB800\uC2B5\uB2C8\uB2E4.' : '\uC88B\uC544\uC694\uB97C \uCDE8\uC18C\uD588\uC2B5\uB2C8\uB2E4.') : '');
                }).fail(function (xhr) {
                    // A timed-out write may have committed: refresh state before another click.
                    $message.text(messageFrom(xhr));
                    $retry.prop('hidden', false);
                    if (xhr && xhr.status === 429) {
                        var seconds = Number(xhr.getResponseHeader && xhr.getResponseHeader('Retry-After'));
                        if (!isFinite(seconds) || seconds <= 0) seconds = 60;
                        seconds = Math.min(120, Math.ceil(seconds));
                        cooldownUntil = Date.now() + seconds * 1000;
                        $retry.prop('disabled', true).text(seconds + '\uCD08 \uD6C4 \uB2E4\uC2DC \uD655\uC778');
                        window.setTimeout(function () {
                            $retry.prop('disabled', false).text('\uB2E4\uC2DC \uD655\uC778');
                            $message.text('\uB2E4\uC2DC \uD655\uC778\uC744 \uB20C\uB7EC \uC88B\uC544\uC694 \uC0C1\uD0DC\uB97C \uD655\uC778\uD574\uC8FC\uC138\uC694.');
                        }, seconds * 1000);
                    }
                }).always(function () { busy = false; });
            }
            $button.on('click', function () { request('set'); });
            $button.on('keydown', function (event) {
                if (event.keyCode === 13 || event.keyCode === 32) { event.preventDefault(); request('set'); }
            });
            $retry.on('click', function () { request('status'); });
            request('status');
        });
    });
})(window.jQuery);
