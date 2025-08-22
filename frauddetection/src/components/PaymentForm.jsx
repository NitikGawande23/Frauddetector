import { useState } from "react";

export default function PaymentForm({ email, setFraudData }) {
  const [amount,setAmount]=useState(""); const [location,setLocation]=useState(""); const [payment,setPayment]=useState("");

  const handleSubmit=async()=>{
    const res=await fetch("http://localhost:5000/api/check_fraud",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email,amount:Number(amount),location,payment_method:payment})});
    const data=await res.json(); setFraudData(data);
    if(!data.fraud) alert("Transaction Approved!");
  }

  return (
    <div className="flex flex-col items-center justify-center h-screen bg-gradient-to-r from-green-400 to-blue-400">
      <h1 className="text-3xl font-bold text-white mb-4">Make Payment</h1>
      <input type="number" placeholder="Amount" value={amount} onChange={e=>setAmount(e.target.value)} className="mb-2 p-2 rounded w-72"/>
      <input type="text" placeholder="Location" value={location} onChange={e=>setLocation(e.target.value)} className="mb-2 p-2 rounded w-72"/>
      <input type="text" placeholder="Payment Method" value={payment} onChange={e=>setPayment(e.target.value)} className="mb-2 p-2 rounded w-72"/>
      <button onClick={handleSubmit} className="bg-white text-green-600 px-6 py-2 rounded font-bold mt-2 hover:bg-green-600 hover:text-white transition">Pay</button>
    </div>
  )
}
