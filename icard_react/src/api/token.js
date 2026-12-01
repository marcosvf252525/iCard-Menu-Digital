import { TOKEN } from "../utils/constants"

export function setToken(token) {
    localStorage.setItem(TOKEN, token);
}


export function getToken(){
    return localStorage.getItem(TOKEN);
}

export function removeToken(){
    localStorage.removeItem(TOKEN);
}

// Cabeceras para las acciones que solo puede hacer el personal con sesión iniciada
export function authHeaders() {
    return {
        "Content-Type": "application/json",
        Authorization: `Bearer ${getToken()}`,
    };
}