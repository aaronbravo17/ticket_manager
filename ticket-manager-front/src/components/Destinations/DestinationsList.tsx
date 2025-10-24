import {useEffect, useState} from "react";
import {deleteDestination, getDestinations} from "../../services/api.ts";
import {formatDate} from "../../utils/formatters.ts";
import 'datatables.net-dt/css/dataTables.dataTables.min.css';
import $ from 'jquery';
import 'datatables.net-dt';
import type {Destination} from "../../interfaces/Destination.ts";
import {Link, useNavigate} from "react-router-dom";

function DestinationsList() {
    const navigate = useNavigate();
    const [destinations, setDestinations] = useState<Destination[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        async function fetchData() {
            try {
                const data = await getDestinations();
                setDestinations(data.results);
                // eslint-disable-next-line @typescript-eslint/no-unused-vars
            } catch (err) {
                setError("No se pudo cargar la lista de destinos.");
            } finally {
                setLoading(false);
            }
        }
        fetchData();
    }, []);
    useEffect(() => {
        if (destinations.length > 0) {
            const table = $('#dataTable').DataTable();
            return () => {
                table.destroy();
            };
        }
    }, [destinations]);
    const handleDelete = async (id: number) => {
        const confirmDelete = window.confirm("¿Seguro que deseas eliminar este destino?");
        if (!confirmDelete) return;

        try {
            await deleteDestination(id);
            alert("Destino eliminado correctamente ✅");
            navigate(0);
        } catch (err) {
            alert(`${err} Error al eliminar el destino ❌`);
        }
    };


    if (loading) return <p>Cargando destinos...</p>;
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
                                    <th>Nombre</th>
                                    <th>Code</th>
                                    <th>Creado</th>
                                    <th>Editar</th>
                                    <th>Eliminar</th>
                                </tr>
                                </thead>

                                <tbody>
                                {destinations.map((d: Destination) => (
                                    <tr key={d.id}>
                                        <td>{d.id}</td>
                                        <td>{d.name}</td>
                                        <td>{d.code}</td>
                                        <td>{formatDate(d.created_at!)}</td>
                                        <th>
                                            <Link
                                                to={`/destination/${d.id}/edit`}
                                                className="btn btn-warning btn-circle"
                                                title="Editar"
                                            >
                                                <i className="fas fa-edit"></i>
                                            </Link>
                                        </th>
                                        <th>
                                            <button
                                                onClick={() => handleDelete(d.id!)}
                                                className="btn btn-danger btn-circle"
                                                title="Eliminar"
                                            >
                                                <i className="fas fa-trash"></i>
                                            </button>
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

export default DestinationsList;