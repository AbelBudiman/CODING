$(document).ready(function () {
    $("#loadBtn").click(function () {
        $.get( soal1.txt, function(data){
            $("#result").html("");
            
            let paragraphs = data.split("-");

        $.each(paragraphs, function(index,item){
            let text = item.trim();
            
            if (text !== "") {
            }
        });
        }).fails(function(){
            alert("File gagal dimuat!");
        });
    });
});