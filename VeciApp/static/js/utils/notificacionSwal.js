const notificacionSwal = (titleText, text, icon, confirmButtonText, callback) => {
  Swal.fire({
    title: "¿Estas Seguro?",
    text: "¡No podrás revertir esto!",
    icon: "warning",
    showCancelButton: true,
    confirmButtonColor: "#1F7A5C",
    cancelButtonColor: "#d33",
    confirmButtonText: "Sí, Eliminar"
  }).then((result) => {
    if (result.isConfirmed) {
    
      Swal.fire({
        title: "Eliminado",
        text: "Servicio eliminado correctamente",
        icon: "success"
      });

      // tiempo de demora de la alerta de eliminado
      setTimeout(() => {
        if (callback) callback();
      }, 2000);
    }
  });
};
