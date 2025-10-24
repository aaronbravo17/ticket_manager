import {BrowserRouter, Routes, Route, Navigate} from "react-router-dom";
import Login from "../components/Login";
import Dashboard from "../components/Dashboard";
import TicketsLayout from "../layouts/TicketsLayout.tsx";
import DestinationsList from "../components/Destinations/DestinationsList.tsx";
import DestinationForm from "../components/Destinations/DestinationForm.tsx";
import ReservationForm from "../components/Reservations/ReservationForm.tsx";
import ReservationsList from "../components/Reservations/ReservationsList.tsx";

function AppRoutes() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/" element={<Login/>}/>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/dashboard" element={<Dashboard/>}/>
                    </Route>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/reservations" element={<ReservationsList/>}/>
                    </Route>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/reservation/new" element={<ReservationForm/>}/>
                    </Route>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/reservation/:id/edit" element={<ReservationForm/>}/>
                    </Route>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/destinations" element={<DestinationsList/>}/>
                    </Route>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/destination/new" element={<DestinationForm/>}/>
                    </Route>
                    <Route element={<TicketsLayout/>}>
                        <Route path="/destination/:id/edit" element={<DestinationForm/>}/>
                    </Route>
                    <Route path="*" element={<Navigate to="/"/>}/>
            </Routes>
        </BrowserRouter>
    );
}

export default AppRoutes;