package com.example.demo; // Asegúrate que coincida con tu paquete

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class InventarioController {

    @Autowired
    private InventarioService inventarioService;

    @PostMapping("/productos")
    public ResponseEntity<?> crearProducto(@RequestBody Map<String, Object> data) {
        try {
            String nombre = data.get("nombre").toString();
            double precio = Double.parseDouble(data.get("precio").toString());
            int stock = Integer.parseInt(data.get("stock").toString());
            
            inventarioService.crearProducto(nombre, precio, stock);
            return ResponseEntity.ok().body(Map.of("mensaje", "Producto creado exitosamente"));
        } catch (Exception e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }

    @PostMapping("/pedidos")
    public ResponseEntity<?> registrarPedido(@RequestBody Map<String, Object> detalle) {
        try {
            int idPedido = Integer.parseInt(detalle.get("idPedido").toString());
            int idProducto = Integer.parseInt(detalle.get("idProducto").toString());
            int cantidad = Integer.parseInt(detalle.get("cantidad").toString());
            double precio = Double.parseDouble(detalle.get("precioUnidad").toString());

            inventarioService.registrarPedido(idPedido, idProducto, cantidad, precio);
            return ResponseEntity.ok().body(Map.of("mensaje", "Pedido registrado y stock actualizado"));
        } catch (RuntimeException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }
}