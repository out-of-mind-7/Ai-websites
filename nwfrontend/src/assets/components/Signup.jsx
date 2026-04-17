import axios from "axios"
import { useState } from "react"

function Signup(){

const [username,setUsername] = useState("")
const [email,setEmail] = useState("")
const [phone,setPhone] = useState("")
const [password,setPassword] = useState("")

const register = async () => {

try{

await axios.post(
"http://127.0.0.1:8000/api/signup/",
{
username,
email,
phone,
password
})

alert("User Registered Successfully")

}catch(error){

alert("Registration Failed")

}

}

return(

<div>

<h2>Signup</h2>

<input
placeholder="Username"
onChange={(e)=>setUsername(e.target.value)}
/>

<br/><br/>

<input
placeholder="Email"
onChange={(e)=>setEmail(e.target.value)}
/>

<br/><br/>

<input
placeholder="Mobile Number"
onChange={(e)=>setPhone(e.target.value)}
/>

<br/><br/>

<input
type="password"
placeholder="Password"
onChange={(e)=>setPassword(e.target.value)}
/>

<br/><br/>

<button onClick={register}>Signup</button>

</div>

)

}

export default Signup