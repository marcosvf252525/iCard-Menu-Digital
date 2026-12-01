import { useContext } from "react";
import { AuthContext } from "../context";

//cuando usemos el useAuth ejecutara esto, y el usecontext obtendra el valor de nustro contexto
export const useAuth = () => useContext(AuthContext);