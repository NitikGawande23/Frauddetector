import { useState } from "react";

export default function OTPVerification({ email, onVerified }) {
  const [otp,setOtp]=useState(""); const [error,setError]=useState("");

  const handleVerify=async()=>{
    const res=await fetch("http://localhost:5000/api/verify_otp",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email,otp})});
    const data=await res.json();
    if(res.ok) { onVerified(); alert("OTP verified! Transaction Completed"); }
    else setError(data.message);
  }

  return (
    <div className="flex flex-col items-center justify-center h-screen bg-gradient-to-r from-red-400 to-yellow-400">
      <h1 className="text-3xl font-bold text-white mb-4">OTP Verification</h1>
      <input type="text" placeholder="Enter OTP" value={otp} onChange={e=>setOtp(e.target.value)} className="mb-2 p-2 rounded w-72"/>
      <button onClick={handleVerify} className="bg-white text-red-600 px-6 py-2 rounded font-bold mt-2 hover:bg-red-600 hover:text-white transition">Verify</button>
      {error && <p className="text-black mt-2">{error}</p>}
    </div>
  )
}
