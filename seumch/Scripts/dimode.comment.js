(function () {
    $(document).ready(function () {
        autolink($('#dimodeComment .comment-list .each-comment  .list-content'));

        /* 특정 댓글 배경 색상 변경 시작 */
        var url = location.href;
        url = url.split('#');

        if (url.length > 1) {
            var targetComment = url[url.length - 1];
            $('#' + targetComment).css('background', '#ffffe4');

            // 모바일의 경우 FIXED 되어있는 GNB 부분이 가릴 가능성이 높아 0.3초 후 70px 상향 조정함.
            if ($(document).width() < 767) {
                setTimeout(function () {
                    $('html, body').animate({
                        scrollTop: $(document).scrollTop() - 70
                    }, 300);
                }, 300);
            }

            setTimeout(function () {
                $('#' + targetComment).css('background', 'none');
            }, 3000);
        }
        /* 특정 댓글 배경 색상 변경 끝 */

        /* 작성 관련 시작 */
        $(document).on('click', '#dimodeComment form .submit-btn', function () {
            // 👇 여기서 $form 변수를 먼저 선언해 줘야 해! (클릭한 버튼이 속한 폼)
            var $form = $(this).closest('form');
            var argContent = $form.find('textarea.content').val().trim();

            if (dimodeLib.isNullOrEmpty(argContent)) {
                dimodeLib.bandMessage('warning', '내용을 작성해주세요.');
                $form.find('textarea.content').focus();
                return false;
            }

            if ($form.find("input[name='writerAnony']").length > 0) {
                if (dimodeLib.isNullOrEmpty($form.find("input[name='writerAnony']").val().trim())) {
                    dimodeLib.bandMessage('warning', '이름을 입력해주세요.');
                    $form.find("input[name='writerAnony']").focus();
                    return false;
                }
            }

            if ($form.find("input[name='password']").length > 0) {
                if (dimodeLib.isNullOrEmpty($form.find("input[name='password']").val().trim())) {
                    dimodeLib.bandMessage('warning', '암호를 입력해주세요.');
                    $form.find("input[name='password']").focus();
                    return false;
                }
            }

            dimodeLib.bandMessage('warning', '처리 중입니다.');
            $form.find('input[name=commentContent]').val(argContent);

            // AJAX 전송 직전에 폼 데이터를 만들면서 토큰 중복을 강제로 하나만 남김
            var formData = $form.serializeArray();
            var tokenCount = 0;
            var cleanData = $.param(formData.filter(function (item) {
                if (item.name === '__RequestVerificationToken') {
                    tokenCount++;
                    return tokenCount === 1; // 첫 번째 토큰만 통과시킴
                }
                return true;
            }));

            $.ajax({
                url: '/Comment/Add',
                type: 'POST',
                data: cleanData, // 👈 옛날 코드 대신 위에서 정리한 cleanData를 전송!
                success: function (returnData) {
                    if (returnData === 'success') {
                        $form.find('textarea.content').val('');
                        $form.find('textarea.content').focus();

                        dimodeLib.bandMessageCookie('success', '저장하였습니다.');
                        location.reload();
                    }
                    else if (returnData === 'writeLimit') {
                        dimodeLib.bandMessage('warning', '짧은 시간에 댓글을 여러 개 작성하여 잠시 제한되었습니다. 몇 분 뒤에 다시 작성해주세요.', 0);
                    }
                    else if (returnData === 'ipBlocked') {
                        dimodeLib.bandMessage('danger', '지금 접속한 곳에서는 댓글을 작성할 수 없습니다. 홈페이지 회사로 문의주세요.', 0);
                    }
                    else if (returnData === 'newMember') {
                        dimodeLib.bandMessage('warning', '회원가입 후 일정 시간이 지나야 댓글을 작성할 수 있습니다. 나중에 다시 시도해주세요.', 0);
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
        /* 작성 관련 끝 */

        /* 답글 버튼 클릭 로직 (신규 - UI 안내 문구 추가) */
        $(document).on('click', '.comment-actions a.reply', function (e) {
            e.preventDefault();

            var $parentComment = $(this).closest('.each-comment');
            var parentU = $parentComment.find('input[name="commentU"]').val();

            // 👇 추가: 원본 댓글의 작성자 이름 가져오기
            var targetName = $parentComment.find('.list-writer b').text();

            var $replyArea = $('#reply_area_' + parentU);

            var $originalForm = $('#dimodeComment form.write-form').first();

            if ($originalForm.length === 0) {
                alert('댓글 쓰기 권한이 없습니다.');
                return;
            }

            // 이미 열려있으면 닫기
            if ($replyArea.children().length > 0) {
                $replyArea.empty();
                return;
            }

            // 다른 열려있는 답글창 모두 닫기
            $('.reply-area').empty();

            var $replyForm = $originalForm.clone();

            $replyForm.find('textarea').val('');

            // 부모 번호 셋팅
            $replyForm.find('input[name="parentCommentU"]').remove();
            $replyForm.append('<input type="hidden" name="parentCommentU" value="' + parentU + '" />');

            // 👇 핵심: 폼 최상단에 "누구에게 답글을 쓰는지" 표시하는 뱃지 추가 (닫기 버튼 포함)
            var replyBadgeHtml =
                '<div class="reply-target-badge" style="margin-bottom: 12px; color: #495057; font-size: 13px; font-weight: 600; padding: 8px 12px; background: #e9ecef; border-radius: 4px; display: inline-block;">' +
                '↳ <span style="color:#007bff;">' + targetName + '</span> 님에게 답글 작성 중... ' +
                '<a style="cursor:pointer; color:#868e96; margin-left:8px; font-weight:normal;" class="cancel-reply">✕ 취소</a>' +
                '</div>';

            $replyForm.prepend(replyBadgeHtml);

            $replyArea.append($replyForm);

            setTimeout(function () {
                $replyForm.find('textarea').focus();
            }, 100);
        });

        // 👇 추가: '✕ 취소' 버튼을 눌렀을 때 답글 폼 닫기 이벤트
        $(document).on('click', '.cancel-reply', function (e) {
            e.preventDefault();
            $(this).closest('.reply-area').empty();
        });

        /* 리스트 관련 시작 */
        $(document).on('click', '.comment-actions a', function () {
            var writerU = $(this).parents('.each-comment').find('input[name="writerU"]').val();

            if ($(this).hasClass('modify')) {
                $(this).html("저장");
                $(this).siblings().html("취소");
                $(this).parent().parent().find(".list-content").html("<textarea class='form-control list-update' cols='50' rows='4' autofocus>" +
                    $(this).parent().parent().find(".list-content").text() +
                    "</textarea>");
                $(this).removeClass('modify').addClass('save').siblings('.delete').removeClass('delete').addClass('cancel');
            }
            else if ($(this).hasClass('delete')) {
                if (confirm('삭제하시겠습니까?')) {
                    var args = $(this).parents('.each-comment').serialize();
                    console.log(args);
                    $.ajax({
                        url: '/Comment/Delete',
                        type: 'POST',
                        data: args,
                        success: function (returnData) {
                            if (returnData === 'success') {
                                dimodeLib.bandMessage('success', '삭제하였습니다.');
                                location.reload();
                            }
                            else if (returnData === 'password') {
                                dimodeLib.bandMessage('danger', '암호가 일치하지 않습니다.', 0);
                            }
                            else {
                                dimodeLib.bandMessage('danger', '오류가 있습니다.#1', 0);
                            }
                        },
                        error: function () {
                            dimodeLib.bandMessage('danger', '오류가 있습니다.#2', 0);
                        }
                    });
                }
            }
            else if ($(this).hasClass('cancel')) {
                $(this).html("삭제");
                $(this).siblings().html("수정");
                $(this).removeClass('cancel').addClass('delete').siblings('.save').removeClass('save').addClass('modify');
                $(this).parent().parent().find(".list-content").html($(this).parent().parent().find(".list-content").text());
            }
            else if ($(this).hasClass('save')) {
                var $form = $(this).closest('form');
                $form.find('input[name=comment-list-content]').val($form.find('textarea').val());

                $.ajax({
                    url: '/Comment/Update',
                    type: 'POST',
                    data: $form.serialize(),
                    success: function (returnData) {
                        if (returnData === 'success') {
                            dimodeLib.bandMessage('success', '수정하였습니다.');
                            location.reload();
                        }
                        else if (returnData === 'password') {
                            dimodeLib.bandMessage('danger', '암호가 일치하지 않습니다.', 0);
                        }
                        else {
                            dimodeLib.bandMessage('danger', '오류가 있습니다.#1', 0);
                        }
                    },
                    error: function () {
                        dimodeLib.bandMessage('danger', '오류가 있습니다.#2', 0);
                    }
                });
            }
        });
        /* 리스트 관련 끝 */
    });
})(jQuery);