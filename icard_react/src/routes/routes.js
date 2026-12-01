import routerAdmin from "./routes.admin";
import routerClient from "./routes.client";
import { Error404 } from "../pages";
import { BasicLayout } from "../layouts";
//nuestras rutas combinadas, concadenar el valor de cada importaciones en una constante.
//"..." devuelve en contenido
const routes = [
    ...routerAdmin, 
    ...routerClient,
    {
        path: "*",
        layout: BasicLayout,
        component: Error404
    }
];

export default routes;