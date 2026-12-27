(function ($) {
    /*
        이 스크립트는 게시판 보기 형식(리스트/갤러리/웹진) 전환을 처리합니다.
        고른 값은 DB가 아니라 방문자 브라우저의 쿠키에만 저장하므로, 사람마다 다르게 볼 수 있습니다.
    */

    var cookiePrefix = 'dimodeBoardViewType_';
    var cookieExpires = 365;

    $(document).ready(function () {

        $(document).on('click', '#dimodeBoard .board-view-types .view-type-btn', function () {

            var button = $(this);

            if (button.hasClass('selected'))
                return false;

            var moduleU = button.closest('.board-view-types').attr('data-module_u');
            var viewType = button.attr('data-value');

            if (dimodeLib.isNullOrEmpty(moduleU) || dimodeLib.isNullOrEmpty(viewType))
                return false;

            $.cookie(cookiePrefix + moduleU, viewType, { expires: cookieExpires, path: '/' });

            // 주소에 viewType이 남아 있으면 쿠키보다 우선하므로 지우고 새로 불러옵니다.
            var search = dimodeLib.removeArgument(location.search, 'viewType');

            if (search === location.search)
                location.reload();
            else
                location.href = location.pathname + search + location.hash;

            return false;
        });
    });
})(jQuery);
