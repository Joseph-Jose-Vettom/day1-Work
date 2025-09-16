import { useState } from "react";
import { register as apiRegister } from "../api/auth";
import { useNavigate } from "react-router-dom";

export default function Register() {
  const navigate = useNavigate();
  const [form, setForm] = useState({ email: "", password: "", displayName: "" });
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await apiRegister(form);
      if (res.detail === "User registered") {
        setSuccess("Registration successful! Please login.");
        setError("");
        setTimeout(() => navigate("/login"), 1500);
      } else {
        setError(res.detail || "Registration failed");
      }
    } catch (err) {
      setError("Server error");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded shadow-md w-96">
        <h2 className="text-2xl font-bold mb-6 text-center">Register</h2>
        {error && <p className="text-red-500 mb-4">{error}</p>}
        {success && <p className="text-green-500 mb-4">{success}</p>}
        <input name="displayName" placeholder="Display Name" value={form.displayName} onChange={handleChange} className="w-full p-3 mb-4 border rounded" required />
        <input type="email" name="email" placeholder="Email" value={form.email} onChange={handleChange} className="w-full p-3 mb-4 border rounded" required />
        <input type="password" name="password" placeholder="Password" value={form.password} onChange={handleChange} className="w-full p-3 mb-4 border rounded" required />
        <button type="submit" className="w-full p-3 bg-green-600 text-white rounded hover:bg-green-700">Register</button>
      </form>
    </div>
  );
}
