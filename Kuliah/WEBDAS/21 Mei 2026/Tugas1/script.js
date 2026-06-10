$(document).ready(function(){
    $("#btntambah").click(function(){
        $("#btntambah").text("Sedang memuat...");
        var angka = Math.floor(Math.random() * 50) + 1;
        $.get("https://fakestoreapi.com/products/"+angka ,function(data){
            $("#btntambah").text("Tambah Produk Acak");
            $("#emptytext").hide();
            var card = `
                <div class="card">
                    <img src="${data.image}">
                    <div class="judul">
                        ${data.title}
                    </div>
                    <div class="harga">
                        $${data.price}
                    </div>
                    <button class="btnhapus">
                        Hapus Produk
                    </button>
                </div>
            `;
            $("#etalase").append(card);
        });
    });
    $("#etalase").on("click", ".btnhapus", function(){
        $(this).parent().remove();
        if($(".card").length == 0){
            $("#emptyText").show();
        }
    });
});