$(document).ready(function(){
  
    let preloadbg = document.createElement("img");
    preloadbg.src = "https://s3-us-west-2.amazonaws.com/s.cdpn.io/245657/timeline1.png";
      
    
    $(".friend").each(function(){   
      $(this).click(function(){
        let childOffset = $(this).offset();
        let parentOffset = $(this).parent().parent().offset();
        let childTop = childOffset.top - parentOffset.top;
        let clone = $(this).find('img').eq(0).clone();
        let top = childTop+12+"px";
        
        $(clone).css({'top': top}).addClass("floatingImg").appendTo("#chatbox");                  
        
        setTimeout(function(){$("#profile p").addClass("animate");$("#profile").addClass("animate");}, 100);
        setTimeout(function(){
          $("#chat-messages").addClass("animate");
          $('.cx, .cy').addClass('s1');
          setTimeout(function(){$('.cx, .cy').addClass('s2');}, 100);
          setTimeout(function(){$('.cx, .cy').addClass('s3');}, 200);     
        }, 150);                            
        
        $('.floatingImg').animate({
          'width': "68px",
          'left':'108px',
          'top':'20px'
        }, 200);
        
        let name = $(this).find("p strong").html();
        let email = $(this).find("p span").html();                            
        $("#profile p").html(name);
        $("#profile span").html(email);     
        
        $(".message").not(".right").find("img").attr("src", $(clone).attr("src"));                  
        $('#friendslist').fadeOut();
        $('#chatview').fadeIn();
      
        
        $('#close').unbind("click").click(function(){       
          $("#chat-messages, #profile, #profile p").removeClass("animate");
          $('.cx, .cy').removeClass("s1 s2 s3");
          $('.floatingImg').animate({
            'width': "40px",
            'top':top,
            'left': '12px'
          }, 200, function(){$('.floatingImg').remove()});        
          
          setTimeout(function(){
            $('#chatview').fadeOut();
            $('#friendslist').fadeIn();       
          }, 50);
        });
        
      });
    });     
  });