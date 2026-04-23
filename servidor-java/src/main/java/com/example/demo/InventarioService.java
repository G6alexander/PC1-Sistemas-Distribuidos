package com.example.demo; // Cambia "demo" si le pusiste otro nombre al proyecto

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class InventarioService {

    @Autowired
    private JdbcTemplate jdbcTemplate;

    public void crearProducto(String nombre, double precio, int stock) {
        // Al ser IdProducto AUTO_INCREMENT, no lo incluimos en el INSERT
        String sql = "INSERT INTO productos (NombreProducto, PrecioUnidad, UnidadesEnExistencia) VALUES (?, ?, ?)";
        jdbcTemplate.update(sql, nombre, precio, stock);
    }

    @Transactional
    public void registrarPedido(int idPedido, int idProducto, int cantidad, double precioUnidad) {
        // 1. Consultar stock actual y bloquear la fila para concurrencia (FOR UPDATE)
        String sqlStock = "SELECT UnidadesEnExistencia FROM productos WHERE idProducto = ? FOR UPDATE";
        Integer stockActual = jdbcTemplate.queryForObject(sqlStock, Integer.class, idProducto);

        if (stockActual == null || stockActual < cantidad) {
            throw new RuntimeException("Stock insuficiente para el producto ID: " + idProducto);
        }

        // 2. Reducir inventario de manera atómica
        String sqlUpdateStock = "UPDATE productos SET UnidadesEnExistencia = UnidadesEnExistencia - ? WHERE idProducto = ?";
        jdbcTemplate.update(sqlUpdateStock, cantidad, idProducto);

        // 3. Registrar el detalle del pedido
        String sqlInsertDetalle = "INSERT INTO detalle (idPedido, idProducto, precioUnidad, cantidad, descuento) VALUES (?, ?, ?, ?, 0)";
        jdbcTemplate.update(sqlInsertDetalle, idPedido, idProducto, precioUnidad, cantidad);
    }
}