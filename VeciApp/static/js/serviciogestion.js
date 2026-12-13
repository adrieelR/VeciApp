const btnsElimincacion = document.querySelectorAll(".btnEliminacion");

btnsElimincacion.forEach(btn => {
    btn.addEventListener('click', function(e){
        e.preventDefault();
        
     
        const urlEliminar = this.href;
        
     
        notificacionSwal(
            "", "", "", "", 
            () => { window.location.href = urlEliminar; }
        );
    });
});
