import React from 'react';
import { ToastContainer } from "react-toastify"
import { Navigation } from './routes';
import { AuthProvider } from "./context";

export default function App() {
  return (

    //todo lo que esta en provider se llamada children y lo que que llegara en el authprovider
    <AuthProvider>
        <Navigation/> 
        
        <ToastContainer 
        position='bottom-center'
        autoClose={5000}
        hideProgressBar
        newestOnTop
        closeOnClick
        rtl={false}
        pauseOnFocusLoss
        draggable
        pauseOnHover={false}        
        />
    </AuthProvider>
  );
}
