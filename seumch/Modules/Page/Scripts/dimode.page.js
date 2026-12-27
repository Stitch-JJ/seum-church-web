/// <reference path="../../../scripts/dimode.common.library.js" />
(function () {
    jQuery(document).ready(function () {
        // 초기화 클릭시
        jQuery(document).on('click', '#dimodePage .page-actions .reset-btn', function () {
            if (confirm('현재 페이지를 초기화 하시겠습니까?')) {
                dimodeLib.bandMessage('warning', '처리 중입니다.', 0);

                var moduleU = $('#dimodePage .page-actions input[name=moduleU]').val();
                var isMobile = $('#dimodePage .page-actions input[name=isMobile]').val();

                $.ajax({
                    url: '/Page/Reset/' + moduleU,
                    type: 'POST',
                    data: 'isMobile=' + isMobile,
                    success: function (response) {
                        if (response === 'success') {
                            dimodeLib.bandMessageCookie('success', '초기화하였습니다.');
                            location.href = '/Page/Index/' + moduleU;
                        }
                        else if (response === 'noAuth') {
                            dimodeLib.bandMessage('danger', '권한이 없습니다.');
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

        // 페이지가 오시는 길인 경우(구글맵)
        // (2026-11-03) 지도 칸이 화면에 가까워졌을 때(300px 전)만 지도 스크립트를 불러와 그림
        //   지도가 아래쪽에 있으면 페이지가 먼저 뜨고, 지도를 보지 않으면 지도 스크립트(약 300KB)를 받지 않음
        function drawMapUnit(unit) {
            var argMapInfo = $(unit).find('.map-info').text();
            if (!dimodeLib.isNullOrEmpty(argMapInfo)) {
                try {
                    argMapInfo = JSON.parse(argMapInfo.trim());
                } catch (e) {
                    return;   // 위치 정보가 깨졌으면 그리지 않음 (기존 화면 그대로)
                }
                //WayM KakaoMap S
                if (argMapInfo.mapCompany == 'kakao') {
                    dimodeLib.kakaoMapInsert(argMapInfo, $(unit).find('.map-content'));
                } else {
                    dimodeLib.googleMapInsert(argMapInfo, $(unit).find('.map-content'));
                }
                //WayM KakaoMap E
            }
        }

        var mapUnits = jQuery('.dimode-unit[data-type=map]');
        if (mapUnits.length) {
            if (!('IntersectionObserver' in window)) {
                mapUnits.each(function () { drawMapUnit(this); });
            } else {
                var mapObserver = new IntersectionObserver(function (entries) {
                    entries.forEach(function (entry) {
                        if (entry.isIntersecting) {
                            mapObserver.unobserve(entry.target);
                            drawMapUnit(entry.target);
                        }
                    });
                }, { rootMargin: '300px 0px' });

                mapUnits.each(function () { mapObserver.observe(this); });
            }
        }

        // 위젯
        jQuery('.dimode-unit[data-type=widget]').each(function () {
            var widget = $(this);
            var moduleU = widget.attr('data-module_u');
            var kind = widget.attr('data-kind');
            var count = widget.attr('data-count');
            var items = widget.attr('data-items');
            var order = widget.attr('data-order');
            var orderType = widget.attr('data-order_type');
            var width = widget.attr('data-width');
            var height = widget.attr('data-height');

            var args = {
                paramModuleU: moduleU !== undefined ? moduleU : '',
                paramKind: kind !== undefined ? kind : '',
                paramCount: count !== undefined ? count : 0,
                paramItems: items !== undefined ? items : '',
                paramOrder: order !== undefined ? order : '',
                paramOrderType: orderType !== undefined ? orderType : ''
            };

            jQuery.ajax({
                url: '/Document/GetModuleDocuments',
                type: 'POST',
                data: $.param(args),
                success: function (returnData) {
                    widget.html('');
                    if (!dimodeLib.isNullOrEmpty(returnData)) {
                        var documentData = JSON.parse(returnData);
                        if (documentData.length) {
                            switch (kind) {
                                case 'image':
                                    for (var i in documentData) {
                                        var imgData = documentData[i];

                                        var tag = '<a href="/' + imgData.ModuleName + '/' + imgData.ModuleU + '/Detail/' + imgData.DocumentU + '" style="display:inline-block;margin:12px;text-align:center;">';

                                        if (!dimodeLib.isNullOrEmpty(imgData.TitleImage))
                                            tag += '<img src="' + imgData.TitleImage + '" style="width:' + width + 'px; height:' + height + '" /><br />';

                                        tag += '<span style="display:inline-block;padding-top:12px;width:100%;color:#333;">' + imgData.Title + '</span></a>';

                                        widget.append(tag);
                                    }
                                    break;
                            }

                            widget.show();
                        }
                        else {
                            widget.append('<div class="text-center">글이 존재하지 않습니다.</div>');
                        }
                    }
                },
                error: function () {
                    widget.append('<div class="text-center">오류가 있습니다.</div>');
                }
            });
        });

        // =========================================================================
        // 하단 약관 링크(direcTerms) 중복 제거 및 body 맨 아래로 이동
        // =========================================================================
        function arrangeDirecTerms() {
            var $terms = jQuery('[id="direcTerms"]');

            if ($terms.length > 0) {
                if ($terms.length > 1) {
                    $terms.slice(1).remove();
                }
                jQuery('body').append(jQuery('[id="direcTerms"]'));
            }
        }

        arrangeDirecTerms();

        jQuery(document).ajaxComplete(function () {
            arrangeDirecTerms();
        });

        // ==========================================
        // [추가됨] 약관, 개인정보처리방침, 이메일무단수집거부 모달 팝업 로직
        // ==========================================
        var modalHtml = `
        <div id="termsAjaxModal">
            <div class="terms-modal-dialog">
                <div class="terms-modal-header">
                    <span id="termsAjaxModalClose">&times;</span>
                </div>
                <div id="termsAjaxModalBody">
                    </div>
            </div>
        </div>`;
        
        jQuery('body').append(modalHtml);

        // direcTerms 영역 안의 링크(a 태그) 3개 모두에 클릭 이벤트 적용
        jQuery(document).on('click', '#direcTerms a', function (e) {
            e.preventDefault();
            
            var targetUrl = jQuery(this).attr('href'); 
            var $modal = jQuery('#termsAjaxModal');
            var $modalBody = jQuery('#termsAjaxModalBody');

            $modalBody.html('<div style="text-align:center; padding:50px;">데이터를 불러오는 중입니다...</div>');
            $modal.css('display', 'flex').hide().fadeIn(200);

            jQuery.ajax({
                url: targetUrl,
                type: "GET",
                success: function (data) {
                    $modalBody.html(data);
                },
                error: function () {
                    $modalBody.html('<div style="text-align:center; color:red; padding:50px;">내용을 불러오는데 실패했습니다.</div>');
                }
            });
        });

        // 모달 닫기 버튼 클릭
        jQuery(document).on('click', '#termsAjaxModalClose', function () {
            jQuery('#termsAjaxModal').fadeOut(200);
        });

        // 모달 외부 배경 클릭 시 닫기
        jQuery(document).on('click', '#termsAjaxModal', function (e) {
            if (jQuery(e.target).is('#termsAjaxModal')) {
                jQuery(this).fadeOut(200);
            }
        });

    });
})(jQuery);