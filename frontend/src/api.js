import axios from "axios";

const api = axios.create({
    baseURL: "https://lead-router-44e8.onrender.com",
});

export default api;