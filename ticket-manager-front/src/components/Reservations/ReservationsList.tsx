import {Link, useNavigate, useOutletContext,} from "react-router-dom";
import {useEffect, useState} from "react";
import type {ReservationRead} from "../../interfaces/Reservation.ts";
import {getAllReservations, getReservationsByUser, markAsReserved} from "../../services/api.ts";
import $ from "jquery";
import type {User} from "../../interfaces/User.ts";

function ReservationsList() {
    const [reservations, setReservations] = useState<ReservationRead[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);
    const {user} = useOutletContext<{ user: User }>();
    const navigate = useNavigate();

    useEffect(() => {
        async function fetchData() {
            try {
                if (!user) return;
                if (user.is_superuser) {
                    const data = await getAllReservations();
                    setReservations(data.results);
                } else {
                    const data = await getReservationsByUser(user);
                    setReservations(data.results);
                }
                // eslint-disable-next-line @typescript-eslint/no-unused-vars
            } catch (err) {
                setError("No se pudo cargar la lista de reservaciones.");
            } finally {
                setLoading(false);
            }
        }

        fetchData();
    }, [user]);

    useEffect(() => {
        if (reservations.length > 0) {
            const table = $('#dataTable').DataTable();
            return () => {
                table.destroy();
            };
        }
    }, [reservations]);
    const handleBook = async (reservation: ReservationRead) => {
        const confirmDelete = window.confirm("¿Seguro que deseas reservar este destino?");
        if (!confirmDelete) return;

        try {
            const payload = {
                user: reservation.user_obj.id,
                destination: reservation.destination_obj.id,
                travel_date: reservation.travel_date,
                travel_status: "RESV",
            };
            await markAsReserved(reservation.id, payload);
            alert("Viaje eliminado correctamente ✅");
            navigate(0);
        } catch (err) {
            alert(`${err} Error al eliminar el destino ❌`);
        }
    };


    if (loading) return <p>Cargando reservas...</p>;
    if (error) return <p className="text-danger">{error}</p>;
    return (
        <>
            <div className="container-fluid">
                <h1 className="h3 mb-2 text-gray-800"></h1>
                <p className="mb-4"><a
                    href="/destination/new">Nuevo Destino</a></p>
                <div className="card shadow mb-4">
                    <div className="card-header py-3">
                        <h6 className="m-0 font-weight-bold text-primary">Destinos Activos</h6>
                    </div>
                    <div className="card-body">
                        <div className="table-responsive">
                            <table className="table table-bordered" id="dataTable" width="100%" cellSpacing="0">
                                <thead>
                                <tr>
                                    <th>id</th>
                                    <th>Dueño</th>
                                    <th>Destino</th>
                                    <th>Fecha</th>
                                    <th>Estado</th>
                                    <th>Accion</th>
                                </tr>
                                </thead>

                                <tbody>
                                {reservations.map((d: ReservationRead) => (
                                    <tr key={d.id}>
                                        <td>{d.id}</td>
                                        <td>{d.user_obj.username.toUpperCase()}</td>
                                        <td>{d.destination_obj.name}</td>
                                        <td>{d.travel_date}</td>
                                        <td>{d.travel_status}</td>
                                        <th>
                                            <Link
                                                to={`/reservation/${d.id}/edit`}
                                                className="btn btn-warning btn-circle"
                                                title="Detalle"
                                            >
                                                <i className="fas fa-edit"></i>
                                            </Link>
                                            {user.is_superuser && d.travel_status === 'PEND' && (
                                                <button
                                                    onClick={() => handleBook(d)}
                                                    className="btn btn-success btn-circle"
                                                    title="Marcar Reservado"
                                                >
                                                    <i className="fas fa-plane"></i>
                                                </button>
                                            )}
                                        </th>
                                    </tr>
                                ))}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </>
    );
}

export default ReservationsList;