import {useNavigate, useParams} from "react-router-dom";
import {useEffect, useState} from "react";
import {createDestination, getDestination, updateDestination} from "../../services/api.ts";

function DestinationForm() {
    const {id} = useParams();
    const navigate = useNavigate();

    const [formData, setFormData] = useState({
        name: "",
        code: "",
    });

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        setFormData({
            ...formData,
            [e.target.id.replace("input", "").toLowerCase()]: e.target.value,
        });
    };
    useEffect(() => {
        if (id) {
            (async () => {
                try {
                    const data = await getDestination(Number(id));
                    setFormData(data);
                } catch {
                    setError("No se pudo cargar el destino.");
                }
            })();
        }
    }, [id]);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError(null);
        setLoading(true);
        try {
            if (id) {
                await updateDestination(Number(id), formData);
            } else {
                await createDestination(formData);
            }
            navigate("/destinations", {state: {refresh: true}});
        } catch (err) {
            console.error(err);
            setError("No se pudo guardar el destino. Intenta nuevamente.");
        } finally {
            setLoading(false);
        }
    };
    return (
        <>
            <div className="row">

                <div className="col-lg-6">
                    <div className="card shadow mb-4">
                        <div className="card-header py-3">
                            <h6 className="m-0 font-weight-bold text-primary">Nuevo Destino</h6>
                        </div>
                        <div className="card-body">
                            <form onSubmit={handleSubmit}>
                                <div className="form-group">
                                    <label htmlFor="inputName">Nombre</label>
                                    <input type="text" className="form-control" id="inputName"
                                           aria-describedby="emailHelp"
                                           placeholder="Name"
                                           value={formData.name}
                                           onChange={handleChange}
                                           required/>
                                </div>
                                <div className="form-group">
                                    <label htmlFor="inputCode">Código</label>
                                    <input type="text" className="form-control" id="inputCode"
                                           aria-describedby="emailHelp"
                                           placeholder="Código"
                                           value={formData.code}
                                           onChange={handleChange}/>
                                </div>

                                {error && <p className="text-danger">{error}</p>}
                                <button type="submit" className="btn btn-primary"
                                        disabled={loading}>
                                    {loading ? "Guardando..." : "Guardar"}</button>
                            </form>
                        </div>
                    </div>
                </div>
            </div>
        </>
    );
}

export default DestinationForm;