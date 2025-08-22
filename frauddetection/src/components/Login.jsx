import { useState } from "react";

export default function Login({ onLogin }) {
  const [name,setName]=useState(""); const [password,setPassword]=useState(""); const [error,setError]=useState("");

  const handleLogin=async()=>{
    const res=await fetch("http://localhost:5000/api/login",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({name,password})});
    const data=await res.json();
    if(res.ok) onLogin(data.email); else setError("Invalid credentials");
  }

  return (
    <div className="flex flex-col items-center justify-center h-screen bg-gradient-to-r from-purple-400 to-pink-400">
      <h1 className="text-4xl font-bold text-white mb-6">Fraud Detection Login</h1>
      <input type="text" placeholder="Name" className="mb-2 p-2 rounded w-72" value={name} onChange={e=>setName(e.target.value)}/>
      <input type="password" placeholder="Password" className="mb-2 p-2 rounded w-72" value={password} onChange={e=>setPassword(e.target.value)}/>
      <button onClick={handleLogin} className="bg-white text-purple-600 px-6 py-2 rounded font-bold mt-2 hover:bg-purple-600 hover:text-white transition">Login</button>
      {error && <p className="text-red-500 mt-2">{error}</p>}
    </div>
  )
}
