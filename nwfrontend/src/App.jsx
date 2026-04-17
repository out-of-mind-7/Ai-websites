import { BrowserRouter, Routes, Route } from "react-router-dom"
import Login from "./assets/components/Login"
import Signup from "./assets/components/Signup"
import Home from "./assets/components/Home"
import Chat from "./assets/components/Chat"


function App(){
return(

<BrowserRouter>

<Routes>

<Route path="/" element={<Login/>}/>
<Route path="/signup" element={<Signup/>}/>
<Route path="/home" element={<Home/>}/>
<Route path="/chat" element={<Chat/>}/>


</Routes>

</BrowserRouter>

)
}

export default App