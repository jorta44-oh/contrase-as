
UPDATE seguridad.usuario
SET contrasenia = '$argon2id$v=19$m=65536,t=3,p=4$L9fLAVxqKR5pKlQYv2GsEQ$FRWIUusQOpv4jgTK72+idKofmbygL58t/etOF4xTTWA',
    fecha_cambio_contrasenia = NULL,
    intentos_fallidos = 0,
    bloqueado = false,
    estatus = 'ACTIVO',
    usuario_actualiza = 'cadmin'
WHERE usuario = 'jmanuel_pereze@fgjcdmx.gob.mx';
