$(document).ready(function(){

    var suggestions = [
        'Batman','Avengers','Frozen','Joker','Barbie','Spiderman','Interstellar','Titanic'
    ];

    var recentSearch = [];

    function renderSuggestions(query){
        $("#suggestionBox").empty();
        var data = [];
        if(query == ''){
            data = recentSearch;
            for(var i = 0; i < data.length; i++){
                var item = `
                    <div class="item">
                        <span>${data[i]}</span>
                        <span class="btn-del" data-index="${i}">
                            &times;
                        </span>
                    </div>
                `;
                $("#suggestionBox").append(item);
            }
        }else{
            var matched = suggestions.filter(function(s){
                return s.toLowerCase().indexOf(query.toLowerCase()) !== -1;
            });

            for(var i = 0; i < matched.length; i++){
                var item = `
                    <div class="item">
                        ${matched[i]}
                    </div>
                `;
                $("#suggestionBox").append(item);
            }
        }
    }

    $("#searchInput").on("input", function(){
        var query = $.trim($(this).val());
        renderSuggestions(query);
        $("#suggestionBox").show();
    });
    $("#searchInput").on("keypress", function(e){
        if(e.which === 13){
            var query = $.trim($(this).val());
            if(query != ''){
                if(suggestions.indexOf(query) === -1){
                    suggestions.push(query);
                }
                if(recentSearch.indexOf(query) === -1){
                    recentSearch.unshift(query);
                }
                $("#suggestionBox").hide();
                $(this).val('');
            }
        }
    });

    $(document).on("click", function(event){
        var isInside = $(event.target)
        .closest("#searchWrapper")
        .length > 0;
        if(!isInside){
            $("#suggestionBox").hide();
        }
    });

    $("#suggestionBox").on("click", ".btn-del", function(e){
        e.stopPropagation();
        var index = parseInt($(this).data("index"));
        recentSearch.splice(index, 1);
        renderSuggestions('');
    });
});