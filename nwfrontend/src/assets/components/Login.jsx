import axios from "axios"
import { useState } from "react"
import { Link, useNavigate } from "react-router-dom"

function Login(){

const [username,setUsername]=useState("")
const [password,setPassword]=useState("")

const navigate = useNavigate()

const login = async () => {

try{

const res = await axios.post(
"http://127.0.0.1:8000/api/login/",
{
username,
password
}
)

localStorage.setItem("token",res.data.access)

alert("Login success")

navigate("/home")   // redirect to home page

}

catch(error){
alert("Invalid username or password")
}

}

return(
<div>

<h2>Login</h2>

<input
placeholder="username"
onChange={(e)=>setUsername(e.target.value)}
/>

<br/>

<input
type="password"
placeholder="password"
onChange={(e)=>setPassword(e.target.value)}
/>

<br/>

<button onClick={login}>Login</button>

<br/><br/>

<p>
If you are not already signed up? 
<Link to="/signup"> Signup here </Link>
</p>

</div>
)
}

export default Login