(function ($) {
    $(function () {
        // script s
        $(document).ready(function () {
            //홈페이지 메인 유튜브 쇼츠
            //var playlistId = $('.slider .slider-wrapper .slide').eq(0).find('input[name="youtube_list"]').val();
            var playlistId1 = 'PLEM0xf_nMwerzfqepDUvaYi8OiU3DfjfB';
            //var playlistId2 = 'PLKf99cI0NPSQvimCDBlgsabkkWnMnLDvH';

            var apiKey = 'AIzaSyB6Y46_93OZSiHuzlbBOkKc3Cai9l12Liw';
            var url1 = 'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&playlistId=' + playlistId1 + '&key=' + apiKey + '&maxResults=1'; //주일예배 설교
            

            //var url2 = 'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&playlistId=' + playlistId2 + '&key=' + apiKey + '&maxResults=1';

            

            fetch(url1)
                .then(response => {
                    if (!response.ok) {
                        throw new Error('네트워크 응답이 좋지 않습니다.');
                    }
                    return response.json();
                })
                .then(data => {
                    data.items.forEach(item => {
                        const videoId = item.snippet.resourceId.videoId;
                        const title = item.snippet.title;
                        //const url = "https://www.youtube.com/watch?v=" + videoId;
                        const url = "https://www.youtube.com/watch?v=" + videoId + "&list=" + playlistId1 + "&index=1";
                        //https://www.youtube.com/watch?v=KZCqZyKi57g&list=PLEM0xf_nMwerzfqepDUvaYi8OiU3DfjfB&index=1

                        $(".sermon-title").text(title);
                        $("#main-2 a").attr('href', url);

                    });
                })
                .catch(error => {
                    console.error('API 호출 중 오류 발생:', error);
                });

            //fetch(url2)
            //    .then(response => {
            //        if (!response.ok) {
            //            throw new Error('네트워크 응답이 좋지 않습니다.');
            //        }
            //        return response.json();
            //    })
            //    .then(data => {
            //        const videoListDiv = document.getElementById('shorts2');
            //        videoListDiv.innerHTML = ''; // 이전 결과 초기화
            //
            //        data.items.forEach(item => {
            //            const videoId = item.snippet.resourceId.videoId;
            //            //console.log(videoId);
            //            const iframe = document.createElement('iframe');
            //            iframe.src = `https://www.youtube.com/embed/${videoId}?playlist=${videoId}&autoplay=1&mute=1&loop=1`;
            //            //iframe.width = '560';
            //            //iframe.height = '315';
            //            iframe.frameBorder = '0';
            //            iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
            //            iframe.allowFullscreen = true;
            //
            //            videoListDiv.appendChild(iframe); // iframe 추가
            //        });
            //    })
            //    .catch(error => {
            //        console.error('API 호출 중 오류 발생:', error);
            //    });


        });














        var swiper1;
        var swiper2;
        if ($(window).width() > 1199) {
            var galleryS = 3;
        } else if ($(window).width() < 1199 && $(window).width() > 767) {
            galleryS = 2;
        } else {
            galleryS = 1;
        }
        if ($("#main4LM").length > 0) {
            swiper1 = new Swiper('#main4LM', {
                navigation: {
                    nextEl: '#newsNTN',
                    prevEl: '#newsPTN'
                },
                paginationClickable: false,
                slidesPerView: 1,
                preventClicks: false,
                preventClicksPropagation: false,
                loop: true,
                spaceBetween: 0,
                autoplay: false
            });
        }

        if ($("#main4S").length > 0) {
            swiper2 = new Swiper('#main4S', {
                navigation: {
                    nextEl: '#galleryNTN',
                    prevEl: '#galleryPTN'
                },
                paginationClickable: false,
                slidesPerView: galleryS,
                preventClicks: false,
                preventClicksPropagation: false,
                loop: true,
                spaceBetween: 25,
                autoplay: false
            });
        }
















        // script e
    });
})(jQuery);