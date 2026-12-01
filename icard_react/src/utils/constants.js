// URL de la API de Django (se puede cambiar con la variable REACT_APP_API_URL)
export const BASE_API = process.env.REACT_APP_API_URL || "http://127.0.0.1:8000";
export const TOKEN = "token";

export const ORDER_STATUS = {
    PENDING: "PENDING",
    DELIVERED: "DELIVERED",
}

export const PAYMENT_STATUS ={
    PENDING: "PENDING",
    PAID: "PAID",
}