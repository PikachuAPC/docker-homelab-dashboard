
import docker
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def get_dashboard():
    
    client = docker.from_env()
    containers=list(client.containers.list())

    servicios_dsbd = []
    for container in containers:
        if "dashboard.enable" in container.labels and container.labels["dashboard.enable"] == "true":
            nombre = container.name
            url = container.labels.get("dashboard.url", None)
            icon = container.labels.get("dashboard.icon","default-icon")
            datos = {
                "Nombre": nombre,
                "url": url,
                "icono": icon
            }
            servicios_dsbd.append(datos)
    
    tarjetas_html = ""
    for s in servicios_dsbd:
        if s['url']:
            # Tarjeta interactiva con enlace, led verde y efectos hover
            tarjetas_html += f"""
            <a href="{s['url']}" target="_blank" class="group relative block p-6 bg-gray-800/40 backdrop-blur-md rounded-xl border border-gray-700/50 hover:border-indigo-500/50 hover:bg-gray-700/50 transition-all duration-300 transform hover:-translate-y-1 shadow-lg hover:shadow-indigo-500/10">
                <div class="absolute top-4 right-4 flex h-3 w-3">
                    <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                    <span class="relative inline-flex rounded-full h-3 w-3 bg-emerald-500"></span>
                </div>
                <div class="text-3xl mb-3 transform group-hover:scale-110 transition-transform duration-300">{s['icono']}</div>
                <h2 class="text-lg font-semibold tracking-tight text-white group-hover:text-indigo-400 transition-colors">{s['Nombre']}</h2>
                <p class="text-xs text-gray-400 mt-2 flex items-center gap-1 group-hover:text-gray-300">
                    Acceder al servicio 
                    <svg class="w-3 h-3 transform group-hover:translate-x-1 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
                </p>
            </a>
            """
        else:
            # Tarjeta estática (sin enlace), apagada y sin efectos interactivos
            tarjetas_html += f"""
            <div class="relative block p-6 bg-gray-800/20 backdrop-blur-md rounded-xl border border-gray-800 opacity-50">
                <div class="absolute top-4 right-4 flex h-2 w-2">
                    <span class="relative inline-flex rounded-full h-2 w-2 bg-gray-500"></span>
                </div>
                <div class="text-3xl mb-3 filter grayscale">{s['icono']}</div>
                <h2 class="text-lg font-semibold tracking-tight text-gray-400">{s['Nombre']}</h2>
                <p class="text-xs text-gray-500 mt-2">Servicio interno (Sin URL)</p>
            </div>
            """
            
    html_completo = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mi Homelab Dashboard</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
        <style>
            body {{ font-family: 'Inter', sans-serif; }}
        </style>
    </head>
    <body class="bg-slate-950 text-slate-100 min-h-screen p-8 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-slate-900 via-slate-950 to-black">
        <div class="max-w-6xl mx-auto mt-8">
            <header class="mb-12 text-center">
                <h1 class="text-4xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-indigo-400 via-purple-400 to-pink-400 sm:text-5xl">
                    🛰️ Homelab Control Center
                </h1>
                <p class="text-sm text-slate-400 mt-2 tracking-wide uppercase">Service Discovery Activo</p>
            </header>
            
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                {tarjetas_html}
            </div>
        </div>
    </body>
    </html>
    """
    return html_completo
    
    



