(function ($) {
    $(function () {
        $(window).load(function () {
            if ($(window).width() < 992) {
                $("#my-menu").mmenu({
                    // "slidingSubmenus": false,
                    "extensions": [
                        "effect-menu-slide", "pageshadow", "pagedim-black"
                    ],
                    "offCanvas": {
                        "position": "right",
                        "zposition": "front"
                    },
                    "navbar": { "title": "세움교회" }
                });
            }
        });
        $(".footer-bg .footer-date .footer-contacts .footer-href .footer-map").on("mouseover", function () {
            var src = $(this).children("img").attr("src");
            $(this).children("img").attr("src", src.replace("_off", "_on"));
        });
        $(".footer-bg .footer-date .footer-contacts .footer-href .footer-map").on("mouseout", function () {
            var src = $(this).children("img").attr("src");
            $(this).children("img").attr("src", src.replace("_on", "_off"));
        });
        $(".footer-bg .footer-date .footer-contacts .footer-href .footer-donate").on("mouseover", function () {
            var src = $(this).children("img").attr("src");
            $(this).children("img").attr("src", src.replace("_off", "_on"));
        });
        $(".footer-bg .footer-date .footer-contacts .footer-href .footer-donate").on("mouseout", function () {
            var src = $(this).children("img").attr("src");
            $(this).children("img").attr("src", src.replace("_on", "_off"));
        });
        $('#gnb-wrap .all-menu').click(function () {
            $('.gnb-all').fadeIn(500);
        });

        $('.gnb-all .all-wrapper .all-close').click(function () {
            $('.gnb-all').fadeOut(500);
        });
        var index = -1;

        var setGnb2 = function (act, fromA) {
            switch (act) {
                case 'show':
                    var height;
                    $(".gnb2").css("height", "auto")
                    height = $(".gnb2").height();

                    if (!fromA)
                        $(".gnb2").css('height', 0);

                    $(".gnb2").stop().animate({
                        height: height
                    }, 300);
                    break;

                case 'hide':
                    $(".gnb2").stop().animate({ height: 0 }, 150);
                    break;
            }
        }

        $("#gnb > li > a").on({
            mouseenter: function () {
                index = $(this).parent().index();
                console.log(index);
                $("#gnb > li > a").removeClass("active");
                $(this).addClass("active");
                var d2 = $(this).parent().children('ul').html();
                if (!d2) d2 = "";
                $(".subtext_title").html($(this).html());
                $(".gnb2 ul.subul").html(d2);
                    setGnb2('show');
            },
            mouseleave: function () {
                setGnb2('hide');
            }
        });

        $(".gnb2").on({
            mouseenter: function () {
                setGnb2('show', true);
            },
            mouseleave: function () {
                setGnb2('hide');
            }
        });
        if ($(window).width() > 991) {
            $('.navbar-nav > li').hover(function () {
                $(this).find('.dropdown-menu').stop(true, true).delay(50).fadeIn(300);
                $(this).addClass('open').stop(true, true).delay(50);
            }, function () {
                $(this).find('.dropdown-menu').stop(true, true).delay(50).fadeOut(300);
                $(this).removeClass('open').stop(true, true).delay(50);
            });
        }


    });
})(jQuery);



(function ($) {
    $(function () {
        $(document).ready(function () {
            $("#my-menu").mmenu({
                "slidingSubmenus": false,
                "extensions": [
                    "effect-menu-slide"
                ],
                "offCanvas": {
                    "clone": true,
                    "position": "right",
                    "zposition": "front"
                },
                "navbars": [
                    {
                        "position": "top",
                        "content": [
                            "close"
                        ]
                    }
                ]
            });
            $('.mm-navbar.mm-hasbtns .mm-close .mm-sronly').after('<a class="closeMenu"><svg class="svg-inline--fa fa-xmark" aria-hidden="true" focusable="false" data-prefix="fas" data-icon="xmark" role="img" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512" data-fa-i2svg=""><path fill="currentColor" d="M310.6 361.4c12.5 12.5 12.5 32.75 0 45.25C304.4 412.9 296.2 416 288 416s-16.38-3.125-22.62-9.375L160 301.3L54.63 406.6C48.38 412.9 40.19 416 32 416S15.63 412.9 9.375 406.6c-12.5-12.5-12.5-32.75 0-45.25l105.4-105.4L9.375 150.6c-12.5-12.5-12.5-32.75 0-45.25s32.75-12.5 45.25 0L160 210.8l105.4-105.4c12.5-12.5 32.75-12.5 45.25 0s12.5 32.75 0 45.25l-105.4 105.4L310.6 361.4z"></path></svg><!-- <i class="fa-solid fa-xmark"></i> Font Awesome fontawesome.com --></a>');
        });
        
    });
})(jQuery);