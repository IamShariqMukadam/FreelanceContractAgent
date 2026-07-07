import axios from "axios";
export const API = process.env.REACT_APP_API;
export const authFetch = (token) => axios.create({
  baseURL: API,
  headers: { Authorization: `Bearer ${token}` }
});