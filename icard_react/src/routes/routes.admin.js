//Importamos el layour y las paginas
//los index para hacer que los componentes queden limpios, ya no importando cada linea por cada pagina, solo en una página   
import { AdminLayout } from "../layouts";
import { OrdersAdmin, UsersAdmin, CategoriesAdmin, ProductAdmin, TablesAdmin, TableDetailsAdmin, PaymentsHistory } from "../pages/Admin";
//el indes es para hacerlo mas legible y ponerlo en el corchete
//cuando el usuario entre a barra admi va cargar el layaut  y lo ultimo que la ruta sea exacta
const routesAdmin = [
    {
        path: "/admin",
        layout: AdminLayout, 
        component: OrdersAdmin,
    },
    {
        path: "/admin/users",
        layout: AdminLayout,
        component: UsersAdmin,
    },
    {
        path: "/admin/categories",
        layout: AdminLayout,
        component: CategoriesAdmin,
    },
    {
        path: "/admin/products",
        layout: AdminLayout,
        component: ProductAdmin,
    },
    {
        path: "/admin/tables",
        layout: AdminLayout,
        component: TablesAdmin,
    },
    {
        path: "/admin/table/:id",
        layout: AdminLayout,
        component: TableDetailsAdmin,
    },
    {
        path: "/admin/payments-history",
        layout: AdminLayout,
        component: PaymentsHistory,
    },
];

export default routesAdmin;