// panaderia.js

// 1. CORRECCIÓN: Apuntamos al puerto 8000 de tu FastAPI local
const API_URL = 'http://127.0.0.1:8000/productos';
const API_URL_CLIENTES = 'http://127.0.0.1:8000/clientes';

// 1. Cuando la página cargue, pedimos los productos y los clientes al backend
document.addEventListener('DOMContentLoaded', obtenerProductos);
document.addEventListener('DOMContentLoaded', obtenerClientes);

// 2. LEER: Obtener productos (GET)
function obtenerProductos() {
    fetch(API_URL)
        .then(respuesta => respuesta.json())
        .then(productos => {
            const tbody = document.getElementById('products-tbody');
            tbody.innerHTML = ''; // Limpiamos la tabla

            productos.forEach(producto => {
                const fila = document.createElement('tr');
                fila.innerHTML = `
                    <td>${producto.id}</td>
                    <td>${producto.nombre}</td>
                    <td>${producto.descripcion}</td>
                    <td>${producto.categoria}</td>
                    <td>$${producto.precio}</td>
                    <td>${producto.stock}</td>
                    <td>
                        <img src="${producto.imagen}" alt="${producto.nombre}" style="width: 50px; height: auto;">
                    </td>
                    <td>
                        <button onclick="prepararEdicion(${producto.id}, '${producto.nombre}', '${producto.descripcion}', '${producto.categoria}', ${producto.precio}, ${producto.stock}, '${producto.imagen}')">Editar</button>
                        <button onclick="eliminarProducto(${producto.id})" style="background-color: red; color: white;">Eliminar</button>
                    </td>
                `;
                tbody.appendChild(fila);
            });
        })
        .catch(error => console.error('Error al obtener los productos:', error));
}

// 3. CREAR o ACTUALIZAR: Manejar el envío del formulario
document.getElementById('product-form').addEventListener('submit', function(event) {
    event.preventDefault(); // Evitamos que la página se recargue

    // Recolectamos los datos del formulario
    const idOculto = document.getElementById('product-id').value;
    const productoDatos = {
        nombre: document.getElementById('product-name').value,
        descripcion: document.getElementById('product-description').value,
        categoria: document.getElementById('product-category').value,
        precio: parseFloat(document.getElementById('product-price').value),
        stock: parseInt(document.getElementById('product-stock').value),
        imagen: document.getElementById('product-image').value
    };

    if (idOculto === "") {
        // CORRECCIÓN: Si el ID oculto está vacío, es un producto NUEVO (POST)
        // Ya NO generamos un ID aleatorio. La base de datos (SQLite) lo hace sola con el AUTOINCREMENT.
        crearProducto(productoDatos);
    } else {
        // Si hay un ID, estamos ACTUALIZANDO un producto existente (PUT)
        actualizarProducto(idOculto, productoDatos);
    }
});

function crearProducto(producto) {
    fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(producto)
    })
    .then(() => {
        document.getElementById('product-form').reset(); // Limpiar formulario
        obtenerProductos(); // Recargar tabla
        alert('Producto creado exitosamente');
    });
}

function actualizarProducto(id, producto) {
    fetch(`${API_URL}/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(producto)
    })
    .then(() => {
        document.getElementById('product-form').reset();
        document.getElementById('product-id').value = ''; // Limpiar el ID oculto
        obtenerProductos();
        alert('Producto actualizado exitosamente');
    });
}

// 4. ELIMINAR (DELETE)
function eliminarProducto(id) {
    if (confirm('¿Estás seguro de que deseas eliminar este producto?')) {
        fetch(`${API_URL}/${id}`, {
            method: 'DELETE'
        })
        .then(() => {
            obtenerProductos();
            alert('Producto eliminado');
        });
    }
}

// 5. Función auxiliar: Llena el formulario con los datos de la fila para editar
function prepararEdicion(id, nombre, descripcion, categoria, precio, stock, imagen) {
    document.getElementById('product-id').value = id;
    document.getElementById('product-name').value = nombre;
    document.getElementById('product-description').value = descripcion;
    document.getElementById('product-category').value = categoria;
    document.getElementById('product-price').value = precio;
    document.getElementById('product-stock').value = stock;
    document.getElementById('product-image').value = imagen;
    
    // Hacemos scroll hacia arriba para que el usuario vea el formulario
    window.scrollTo(0, 0);
}


// ==========================================================
// SECCIÓN DE CLIENTES (misma lógica que productos, aplicada
// a id_cliente, nombres, apellidos, email, telefono,
// foto_perfil y cliente_activo)
// ==========================================================

// 1. LEER: Obtener clientes (GET)
function obtenerClientes() {
    fetch(API_URL_CLIENTES)
        .then(respuesta => respuesta.json())
        .then(clientes => {
            const tbody = document.getElementById('clients-tbody');
            tbody.innerHTML = ''; // Limpiamos la tabla

            clientes.forEach(cliente => {
                const fila = document.createElement('tr');
                fila.innerHTML = `
                    <td>${cliente.id_cliente}</td>
                    <td>${cliente.nombres}</td>
                    <td>${cliente.apellidos}</td>
                    <td>${cliente.email}</td>
                    <td>${cliente.telefono ?? ''}</td>
                    <td>
                        ${cliente.foto_perfil ? `<img src="${cliente.foto_perfil}" alt="${cliente.nombres}" style="width: 50px; height: auto;">` : ''}
                    </td>
                    <td>${cliente.cliente_activo ? 'Sí' : 'No'}</td>
                    <td>
                        <button onclick="prepararEdicionCliente(${cliente.id_cliente}, '${cliente.nombres}', '${cliente.apellidos}', '${cliente.email}', '${cliente.telefono ?? ''}', '${cliente.foto_perfil ?? ''}', ${cliente.cliente_activo})">Editar</button>
                        <button onclick="eliminarCliente(${cliente.id_cliente})" style="background-color: red; color: white;">Eliminar</button>
                    </td>
                `;
                tbody.appendChild(fila);
            });
        })
        .catch(error => console.error('Error al obtener los clientes:', error));
}

// 2. CREAR o ACTUALIZAR: Manejar el envío del formulario de clientes
document.getElementById('client-form').addEventListener('submit', function(event) {
    event.preventDefault(); // Evitamos que la página se recargue

    // Recolectamos los datos del formulario
    const idOculto = document.getElementById('client-id').value;
    const clienteDatos = {
        nombres: document.getElementById('client-nombres').value,
        apellidos: document.getElementById('client-apellidos').value,
        email: document.getElementById('client-email').value,
        telefono: document.getElementById('client-telefono').value,
        foto_perfil: document.getElementById('client-foto').value,
        cliente_activo: document.getElementById('client-activo').checked
    };

    if (idOculto === "") {
        // Si el ID oculto está vacío, es un cliente NUEVO (POST)
        // La base de datos (SQLite) asigna el id_cliente sola con el AUTOINCREMENT.
        crearCliente(clienteDatos);
    } else {
        // Si hay un ID, estamos ACTUALIZANDO un cliente existente (PUT)
        actualizarCliente(idOculto, clienteDatos);
    }
});

function crearCliente(cliente) {
    fetch(API_URL_CLIENTES, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(cliente)
    })
    .then(() => {
        document.getElementById('client-form').reset();
        document.getElementById('client-activo').checked = true; // Por defecto queda activo
        obtenerClientes(); // Recargar tabla
        alert('Cliente creado exitosamente');
    });
}

function actualizarCliente(id, cliente) {
    fetch(`${API_URL_CLIENTES}/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(cliente)
    })
    .then(() => {
        document.getElementById('client-form').reset();
        document.getElementById('client-id').value = ''; // Limpiar el ID oculto
        document.getElementById('client-activo').checked = true;
        obtenerClientes();
        alert('Cliente actualizado exitosamente');
    });
}

// 3. ELIMINAR (DELETE)
function eliminarCliente(id) {
    if (confirm('¿Estás seguro de que deseas eliminar este cliente?')) {
        fetch(`${API_URL_CLIENTES}/${id}`, {
            method: 'DELETE'
        })
        .then(() => {
            obtenerClientes();
            alert('Cliente eliminado');
        });
    }
}

// 4. Función auxiliar: Llena el formulario con los datos de la fila para editar
function prepararEdicionCliente(id, nombres, apellidos, email, telefono, fotoPerfil, clienteActivo) {
    document.getElementById('client-id').value = id;
    document.getElementById('client-nombres').value = nombres;
    document.getElementById('client-apellidos').value = apellidos;
    document.getElementById('client-email').value = email;
    document.getElementById('client-telefono').value = telefono;
    document.getElementById('client-foto').value = fotoPerfil;
    document.getElementById('client-activo').checked = !!clienteActivo;

    // Hacemos scroll hacia el formulario de clientes
    document.getElementById('client-form-section').scrollIntoView({ behavior: 'smooth' });
}