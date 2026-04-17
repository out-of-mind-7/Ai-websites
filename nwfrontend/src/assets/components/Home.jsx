import axios from "axios"
import { useEffect, useState } from "react"

function Home(){

const [message,setMessage] = useState("")

useEffect(()=>{

const token = localStorage.getItem("token")

axios.get("http://127.0.0.1:8000/api/home/",{
headers:{
Authorization:`Bearer ${token}`
}
})
.then(res=>{
setMessage(res.data.message)
})
.catch(()=>{
alert("Unauthorized")
})

},[])

return(
<div>

<h1>{message}</h1>

</div>
)

}

export default Home