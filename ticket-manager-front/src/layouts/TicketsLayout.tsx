import {Outlet, useNavigate} from "react-router-dom";
import {useEffect, useState} from "react";
import {verifyToken} from "../services/api.ts";
import type {User} from "../interfaces/User.ts";

function TicketsLayout() {
    const navigate = useNavigate();
    const [user, setUser] = useState<User | null>(null);

    useEffect(() => {
        async function fetchData() {
            try {
                const data = await verifyToken();
                setUser(data.user);
                // eslint-disable-next-line @typescript-eslint/no-unused-vars
            } catch (err) {
                alert("No se pudo verificar el token.");
                navigate("/",);
                localStorage.removeItem("Authorization")
            }
        }

        fetchData();
    }, [navigate]);
    return (
        <>
            <div id="wrapper">
                <ul className="navbar-nav bg-gradient-primary sidebar sidebar-dark accordion" id="accordionSidebar">

                    <a className="sidebar-brand d-flex align-items-center justify-content-center" href="/">
                        <div className="sidebar-brand-icon">
                            <i className="fas fa-home"></i>
                        </div>
                        <div className="sidebar-brand-text mx-3">Inicio<sup></sup></div>
                    </a>
                    <hr className="sidebar-divider my-0"/>

                    <li className="nav-item">
                        <a className="nav-link collapsed" href="#" data-toggle="collapse"
                           data-target="#collapseUtilities"
                           aria-expanded="true" aria-controls="collapseUtilities">
                            <i className="fas fa-fw fa-wrench"></i>
                            <span>Menu</span>
                        </a>
                        <div id="collapseUtilities" className="collapse" aria-labelledby="headingUtilities"
                             data-parent="#accordionSidebar">
                            <div className="bg-white py-2 collapse-inner rounded">
                                <h6 className="collapse-header"></h6>
                                    <a className="collapse-item" href="/reservations">Reservas</a>
                                {user?.is_superuser && (
                                    <a className="collapse-item" href="/destinations">Destinos</a>)}
                                <a className="collapse-item" href="/reservation/new">Nueva Reserva</a>
                            </div>
                        </div>
                    </li>

                    <hr className="sidebar-divider d-none d-md-block"/>

                    <div className="text-center d-none d-md-inline">
                        <button className="rounded-circle border-0" id="sidebarToggle"></button>
                    </div>

                </ul>

                <div id="content-wrapper" className="d-flex flex-column">
                    <div id="content">

                        <nav className="navbar navbar-expand navbar-light bg-white topbar mb-4 static-top shadow">

                            <ul className="navbar-nav ml-auto">

                                <div className="topbar-divider d-none d-sm-block"></div>

                                <li className="nav-item dropdown no-arrow">
                                    <a className="nav-link dropdown-toggle" href="#" id="userDropdown" role="button"
                                       data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                                        <span
                                            className="mr-2 d-none d-lg-inline text-gray-600 small">{user?.username?.toUpperCase() ?? ''}</span>
                                        <img className="img-profile rounded-circle"
                                             src="/img/undraw_profile_3.svg"/>
                                    </a>
                                    <div className="dropdown-menu dropdown-menu-right shadow animated--grow-in"
                                         aria-labelledby="userDropdown">
                                        <a className="dropdown-item" href="#" data-toggle="modal"
                                           data-target="#logoutModal">
                                            <i className="fas fa-sign-out-alt fa-sm fa-fw mr-2 text-gray-400"></i>
                                            Cerrar sesión
                                        </a>
                                    </div>
                                </li>

                            </ul>

                        </nav>

                        <Outlet context={{user}}/>

                        <footer className="sticky-footer bg-white">
                            <div className="container my-auto">
                                <div className="copyright text-center my-auto">
                                    <span>Copyright &copy; Your Website 2022</span>
                                    <span>Braimen S.A.</span>
                                </div>
                            </div>
                        </footer>

                    </div>

                </div>

                <a className="scroll-to-top rounded" href="#page-top">
                    <i className="fas fa-angle-up"></i>
                </a>
            </div>

            <div className="modal fade" id="logoutModal" role="dialog" aria-labelledby="exampleModalLabel"
                 aria-hidden="true">
                <div className="modal-dialog" role="document">
                    <div className="modal-content">
                        <div className="modal-header">
                            <h5 className="modal-title" id="exampleModalLabel">Realmente desea abandonar la sesión</h5>
                            <button className="close" type="button" data-dismiss="modal" aria-label="Close">
                                <span aria-hidden="true">×</span>
                            </button>
                        </div>
                        <div className="modal-body">Seleccione "Cerrar sesión" para terminar la sesión actual.</div>
                        <div className="modal-footer">
                            <button className="btn btn-secondary" type="button" data-dismiss="modal">Cancelar</button>
                            <a className="btn btn-primary" href="/logout">Cerrar sesión</a>
                        </div>
                    </div>
                </div>
            </div>
        </>
    );
}

export default TicketsLayout;