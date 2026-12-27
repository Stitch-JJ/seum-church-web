(function ($) {
    $(document).ready(function () {
        var timer = null;
        var timerIdx = 0;
        // 내용에 있는 이미지 클릭 시 확대
        $(document).on('click', '.detail-content img', function () {
            if ($('#imgArea').length < 1)
                $('body').append('<div id="imgArea"></div>');

            $('#imgArea').removeClass('hide');
            $('#imgArea').html($(this).clone());

            var pop = {
                width: $('#imgArea > img').width() + 12,
                height: $('#imgArea > img').height() + 12
            }

            if (pop.width < 100) {
                pop.width = $(document).width();
                pop.height = $(document).height();
            }

            if (pop.width === 0 || pop.height === 0) {
                pop.width = $(document).width();
                pop.height = $(document).height();
            }

            $('#imgArea').addClass('hide');

            dimodeLib.openPop($(this).attr('src'), '_blank', 'width=' + pop.width + ', height=' + pop.height);
        });

        $(".detail-video").addClass("embed-responsive").addClass("embed-responsive-16by9");
        $("#dimodeYoutube").addClass("embed-responsive-item");


        if ($('.theme-list .title-image').length) {
            timer = setInterval(function () {
                var $each = $('.theme-list .title-image').eq(timerIdx++);
                var eachValue = $each.data('video-value');
                
                if ((eachValue != undefined || eachValue != null) && eachValue.indexOf('vimeo') >= 0) {
                    eachValue = eachValue.replace('https://vimeo.com/', '');
                    eachValue = eachValue.replace('https://player.vimeo.com/video/', '');
                    var url = 'https://vimeo.com/api/v2/video/' + eachValue + '.json';
                    $.get(url, function (res) {
                        
                        var value = res[0].thumbnail_large;
                        $each.attr('src', value);
                    
                    });
                }

                if (timerIdx === $('.theme-list .title-image').length)
                    clearInterval(timer);
            }, 50);
        }
    });
})(jQuery);