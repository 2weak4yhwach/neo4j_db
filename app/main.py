from fastapi import FastAPI
from pydantic import BaseModel
from app.models import Player, Hero, Role, Item, Emblem
from neomodel import db as neomodel_db
from app import db
from fastapi.responses import HTMLResponse
app = FastAPI(title="ITD 103: E-Sports OGM API - Full Master CRUD")

#  SCHEMAS

class PlayerCreate(BaseModel): name: str; rank: str
class PlayerUpdate(BaseModel): rank: str

class HeroCreate(BaseModel): name: str; type: str
class HeroUpdate(BaseModel): type: str

class RoleCreate(BaseModel): name: str; lane: str
class RoleUpdate(BaseModel): lane: str

class ItemCreate(BaseModel): name: str; stat: str
class ItemUpdate(BaseModel): stat: str

class EmblemCreate(BaseModel): name: str; talent: str
class EmblemUpdate(BaseModel): talent: str



@app.get("/", tags=["System"])
async def root():
    return {"message": "Master Backend is running! Go to http://127.0.0.1:9000/docs"}

@app.post("/setup", tags=["System"])
async def setup_database():
    neomodel_db.cypher_query("MATCH (n) DETACH DELETE n")
    rasman = Player(name='Rasman', rank='Mythic').save()
    chou = Hero(name='Chou', type='Melee').save()
    fighter = Role(name='Fighter', lane='EXP').save()
    bod = Item(name='Blade of Despair', stat='+160 Physical ATK').save()
    assassin = Emblem(name='Assassin', talent='High and Dry').save()
    
    rasman.mains.connect(chou)
    chou.has_role.connect(fighter)
    chou.equips.connect(bod)
    chou.uses_emblem.connect(assassin)
    return {"message": "Database initialized with default loadout!"}

@app.get("/nodes", tags=["System"])
async def get_all_nested_nodes():
    data = []
    for p in Player.nodes.all():
        player_data = {"player": p.name, "rank": p.rank, "heroes": []}
        for h in p.mains.all():
            hero_data = {
                "hero": h.name, "type": h.type,
                "roles": [r.name for r in h.has_role.all()],
                "items": [i.name for i in h.equips.all()],
                "emblems": [e.name for e in h.uses_emblem.all()]
            }
            player_data["heroes"].append(hero_data)
        data.append(player_data)
    return {"data": data}

#PLAYER CRUD

@app.get("/players", tags=["Players"])
async def get_players(): return [{"name": p.name, "rank": p.rank} for p in Player.nodes.all()]

@app.post("/player", tags=["Players"])
async def create_player(data: PlayerCreate):
    try: return {"message": f"Player {Player(name=data.name, rank=data.rank).save().name} created!"}
    except Exception as e: return {"error": str(e)}

@app.put("/player/{name}", tags=["Players"])
async def update_player(name: str, data: PlayerUpdate):
    try:
        p = Player.nodes.get(name=name)
        p.rank = data.rank
        p.save()
        return {"message": f"Player {name} updated!"}
    except Exception: return {"error": "Player not found."}

@app.delete("/player/{name}", tags=["Players"])
async def delete_player(name: str):
    try: Player.nodes.get(name=name).delete(); return {"message": f"Player {name} deleted!"}
    except Exception: return {"error": "Player not found."}

# HERO CRUD

@app.get("/heroes", tags=["Heroes"])
async def get_heroes(): return [{"name": h.name, "type": h.type} for h in Hero.nodes.all()]

@app.post("/hero", tags=["Heroes"])
async def create_hero(data: HeroCreate):
    try: return {"message": f"Hero {Hero(name=data.name, type=data.type).save().name} created!"}
    except Exception as e: return {"error": str(e)}

@app.put("/hero/{name}", tags=["Heroes"])
async def update_hero(name: str, data: HeroUpdate):
    try:
        h = Hero.nodes.get(name=name)
        h.type = data.type
        h.save()
        return {"message": f"Hero {name} updated!"}
    except Exception: return {"error": "Hero not found."}

@app.delete("/hero/{name}", tags=["Heroes"])
async def delete_hero(name: str):
    try: Hero.nodes.get(name=name).delete(); return {"message": f"Hero {name} deleted!"}
    except Exception: return {"error": "Hero not found."}

#ROLE CRUD

@app.get("/roles", tags=["Roles"])
async def get_roles(): return [{"name": r.name, "lane": r.lane} for r in Role.nodes.all()]

@app.post("/role", tags=["Roles"])
async def create_role(data: RoleCreate):
    try: return {"message": f"Role {Role(name=data.name, lane=data.lane).save().name} created!"}
    except Exception as e: return {"error": str(e)}

@app.put("/role/{name}", tags=["Roles"])
async def update_role(name: str, data: RoleUpdate):
    try:
        r = Role.nodes.get(name=name)
        r.lane = data.lane
        r.save()
        return {"message": f"Role {name} updated!"}
    except Exception: return {"error": "Role not found."}

@app.delete("/role/{name}", tags=["Roles"])
async def delete_role(name: str):
    try: Role.nodes.get(name=name).delete(); return {"message": f"Role {name} deleted!"}
    except Exception: return {"error": "Role not found."}


#TEM CRUD

@app.get("/items", tags=["Items"])
async def get_items(): return [{"name": i.name, "stat": i.stat} for i in Item.nodes.all()]

@app.post("/item", tags=["Items"])
async def create_item(data: ItemCreate):
    try: return {"message": f"Item {Item(name=data.name, stat=data.stat).save().name} created!"}
    except Exception as e: return {"error": str(e)}

@app.put("/item/{name}", tags=["Items"])
async def update_item(name: str, data: ItemUpdate):
    try:
        i = Item.nodes.get(name=name)
        i.stat = data.stat
        i.save()
        return {"message": f"Item {name} updated!"}
    except Exception: return {"error": "Item not found."}

@app.delete("/item/{name}", tags=["Items"])
async def delete_item(name: str):
    try: Item.nodes.get(name=name).delete(); return {"message": f"Item {name} deleted!"}
    except Exception: return {"error": "Item not found."}


#EMBLEM CRUD

@app.get("/emblems", tags=["Emblems"])
async def get_emblems(): return [{"name": e.name, "talent": e.talent} for e in Emblem.nodes.all()]

@app.post("/emblem", tags=["Emblems"])
async def create_emblem(data: EmblemCreate):
    try: return {"message": f"Emblem {Emblem(name=data.name, talent=data.talent).save().name} created!"}
    except Exception as e: return {"error": str(e)}

@app.put("/emblem/{name}", tags=["Emblems"])
async def update_emblem(name: str, data: EmblemUpdate):
    try:
        e = Emblem.nodes.get(name=name)
        e.talent = data.talent
        e.save()
        return {"message": f"Emblem {name} updated!"}
    except Exception: return {"error": "Emblem not found."}

@app.delete("/emblem/{name}", tags=["Emblems"])
async def delete_emblem(name: str):
    try: Emblem.nodes.get(name=name).delete(); return {"message": f"Emblem {name} deleted!"}
    except Exception: return {"error": "Emblem not found."}

@app.post("/player/{player_name}/mains/{hero_name}", tags=["Relationships"])
async def link_player_to_hero(player_name: str, hero_name: str):
    """Links an existing Player to an existing Hero."""
    try:
        # 1. Find the existing player and hero in the database
        p = Player.nodes.get(name=player_name)
        h = Hero.nodes.get(name=hero_name)
        
        # 2. Connect them using Neomodel!
        p.mains.connect(h)
        
        return {"message": f"Success! {p.name} is now connected to {h.name}."}
    except Exception as e:
        return {"error": f"Could not connect: Either the Player or Hero does not exist. ({str(e)})"}
    

@app.post("/hero/{hero_name}/has_role/{role_name}", tags=["Relationships"])
async def link_hero_to_role(hero_name: str, role_name: str):
    """Links an existing Hero to an existing Role."""
    try:
        h = Hero.nodes.get(name=hero_name)
        r = Role.nodes.get(name=role_name)
        h.has_role.connect(r)
        return {"message": f"Success! {h.name} now has the role {r.name}."}
    except Exception as e:
        return {"error": f"Could not connect. ({str(e)})"}

@app.post("/hero/{hero_name}/equips/{item_name}", tags=["Relationships"])
async def link_hero_to_item(hero_name: str, item_name: str):
    """Links an existing Hero to an existing Item."""
    try:
        h = Hero.nodes.get(name=hero_name)
        i = Item.nodes.get(name=item_name)
        h.equips.connect(i)
        return {"message": f"Success! {h.name} now equips {i.name}."}
    except Exception as e:
        return {"error": f"Could not connect. ({str(e)})"}

@app.post("/hero/{hero_name}/uses_emblem/{emblem_name}", tags=["Relationships"])
async def link_hero_to_emblem(hero_name: str, emblem_name: str):
    """Links an existing Hero to an existing Emblem."""
    try:
        h = Hero.nodes.get(name=hero_name)
        e = Emblem.nodes.get(name=emblem_name)
        h.uses_emblem.connect(e)
        return {"message": f"Success! {h.name} now uses the {e.name} emblem."}
    except Exception as e:
        return {"error": f"Could not connect. ({str(e)})"}
    


#INTERACTIVE VISUAL GRAPH UI

@app.get("/graph-data", tags=["System"])
async def get_graph_data():
    """Fetches nodes and edges for the Vis.js interactive graph."""
    # Get all nodes
    nodes_query = "MATCH (n) RETURN id(n) as id, labels(n)[0] as label, n.name as name"
    nodes_res, _ = neomodel_db.cypher_query(nodes_query)
    
    # Get all lines connecting them
    edges_query = "MATCH (n)-[r]->(m) RETURN id(n) as source, id(m) as target, type(r) as type"
    edges_res, _ = neomodel_db.cypher_query(edges_query)
    
    # Assign specific colors to your MLBB categories
    colors = {
        "Player": "#e74c3c",  # Red
        "Hero": "#f1c40f",    # Yellow
        "Role": "#3498db",    # Blue
        "Item": "#2ecc71",    # Green
        "Emblem": "#9b59b6"   # Purple
    }
    
    nodes = [{"id": row[0], "label": row[2], "group": row[1], "color": colors.get(row[1], "#95a5a6")} for row in nodes_res]
    edges = [{"from": row[0], "to": row[1], "label": row[2]} for row in edges_res]
    
    return {"nodes": nodes, "edges": edges}


#VISUAL GRAPH UI

@app.get("/graph-data", tags=["System"])
async def get_graph_data():
    """Fetches nodes, edges, and their properties for the interactive graph."""
    nodes_query = "MATCH (n) RETURN id(n) as id, labels(n)[0] as group, n.name as name, properties(n) as props"
    nodes_res, _ = neomodel_db.cypher_query(nodes_query)
    
    edges_query = "MATCH (n)-[r]->(m) RETURN id(n) as source, id(m) as target, type(r) as label, properties(r) as props, id(r) as edge_id"
    edges_res, _ = neomodel_db.cypher_query(edges_query)
    
    colors = {
        "Player": "#e74c3c", "Hero": "#f1c40f", 
        "Role": "#3498db", "Item": "#2ecc71", "Emblem": "#9b59b6"
    }
    
    nodes = [{"id": row[0], "group": row[1], "label": row[2], "color": colors.get(row[1], "#95a5a6"), "props": row[3] or {}} for row in nodes_res]
    edges = [{"id": row[4], "from": row[0], "to": row[1], "label": row[2], "props": row[3] or {}} for row in edges_res]
    
    return {"nodes": nodes, "edges": edges}


@app.get("/graph-data", tags=["System"])
async def get_graph_data():
    """Fetches nodes, edges, and their properties for the interactive graph."""
    nodes_query = "MATCH (n) RETURN id(n) as id, labels(n)[0] as group, n.name as name, properties(n) as props"
    nodes_res, _ = neomodel_db.cypher_query(nodes_query)
    
    edges_query = "MATCH (n)-[r]->(m) RETURN id(n) as source, id(m) as target, type(r) as label, properties(r) as props, id(r) as edge_id"
    edges_res, _ = neomodel_db.cypher_query(edges_query)
    
    colors = {
        "Player": "#e74c3c", "Hero": "#f1c40f", 
        "Role": "#3498db", "Item": "#2ecc71", "Emblem": "#9b59b6"
    }
    
    nodes = [{"id": row[0], "group": row[1], "label": row[2], "color": colors.get(row[1], "#95a5a6"), "props": row[3] or {}} for row in nodes_res]
    edges = [{"id": row[4], "from": row[0], "to": row[1], "label": row[2], "props": row[3] or {}} for row in edges_res]
    
    return {"nodes": nodes, "edges": edges}

@app.get("/graph", tags=["System"], response_class=HTMLResponse)
async def graph_ui():
    """Serves the interactive graph webpage with a foolproof click listener."""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>ITD 103: Interactive Graph</title>
        <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
        <style type="text/css">
            body { background-color: #121212; color: white; font-family: system-ui, sans-serif; margin: 0; padding: 20px; }
            .container { max-width: 1000px; margin: 0 auto; display: flex; flex-direction: column; gap: 15px; }
            h2 { text-align: center; color: #d4af37; border-bottom: 1px solid #333; margin: 0; padding-bottom: 10px; }
            #mynetwork { width: 100%; height: 60vh; border: 2px solid #333; border-radius: 8px; background-color: #1e1e1e; box-shadow: 0 4px 8px rgba(0,0,0,0.5); }
            #info-panel { background-color: #1e1e1e; border: 2px solid #d4af37; border-radius: 8px; padding: 15px; min-height: 100px; box-shadow: 0 4px 8px rgba(0,0,0,0.5); }
            #info-panel h3 { margin-top: 0; color: #d4af37; border-bottom: 1px solid #333; padding-bottom: 5px; }
            .prop-row { margin-bottom: 5px; font-size: 1.1rem; }
            .prop-key { color: #888; font-weight: bold; text-transform: capitalize; }
            .prop-val { color: #fff; }
            .legend { display: flex; justify-content: center; gap: 15px; }
            .badge { padding: 5px 10px; border-radius: 4px; font-weight: bold; color: #000; font-size: 0.9rem; }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>🎮 E-Sports Knowledge Graph</h2>
            <div class="legend">
                <span class="badge" style="background:#e74c3c; color:white;">Player</span>
                <span class="badge" style="background:#f1c40f;">Hero</span>
                <span class="badge" style="background:#3498db; color:white;">Role</span>
                <span class="badge" style="background:#2ecc71;">Item</span>
                <span class="badge" style="background:#9b59b6; color:white;">Emblem</span>
            </div>
            
            <div id="mynetwork"></div>

            <div id="info-panel">
                <h3>🔍 Selection Details</h3>
                <div id="info-content" style="color: #aaa;">Click on any node (circle) or relationship (arrow) to see its properties here.</div>
            </div>
        </div>

        <script type="text/javascript">
            async function drawGraph() {
                const response = await fetch('/graph-data');
                const data = await response.json();
                
                const container = document.getElementById('mynetwork');
                
                // FIXED: We assign the DataSets to variables so the click listener can query them directly!
                const nodesDataSet = new vis.DataSet(data.nodes);
                const edgesDataSet = new vis.DataSet(data.edges);
                
                const graphData = { nodes: nodesDataSet, edges: edgesDataSet };
                const options = {
                    nodes: { 
                        shape: 'dot', size: 25, 
                        font: { color: '#ffffff', size: 16, face: 'system-ui' }, 
                        borderWidth: 2, shadow: true 
                    },
                    edges: { 
                        width: 2, 
                        font: { color: '#ffffff', align: 'horizontal', size: 12, background: '#121212' }, 
                        arrows: 'to', color: '#555555', 
                        length: 250  // <--- Forces the lines to be much longer!
                    },
                    interaction: { hover: true },
                    physics: { 
                        forceAtlas2Based: { 
                            gravitationalConstant: -150, // <--- Pushes nodes further apart
                            centralGravity: 0.01, 
                            springLength: 250,           // <--- Matches the edge length
                            springConstant: 0.08 
                        }, 
                        maxVelocity: 50, solver: 'forceAtlas2Based', timestep: 0.35 
                    }
                };
                
                const network = new vis.Network(container, graphData, options);

                network.on("click", function (params) {
                    const infoBox = document.getElementById('info-content');
                    
                    if (params.nodes.length > 0) {
                        const nodeId = params.nodes[0];
                        // FIXED: Ask Vis.js directly for the node data
                        const clickedNode = nodesDataSet.get(nodeId);
                        
                        if (clickedNode) {
                            let html = `<div class="prop-row"><span class="prop-key">Category:</span> <span class="prop-val">${clickedNode.group || 'Node'}</span></div>`;
                            if (clickedNode.props) {
                                for (const [key, value] of Object.entries(clickedNode.props)) {
                                    html += `<div class="prop-row"><span class="prop-key">${key}:</span> <span class="prop-val">${value}</span></div>`;
                                }
                            }
                            infoBox.innerHTML = html;
                        }
                    } else if (params.edges.length > 0) {
                        const edgeId = params.edges[0];
                        // FIXED: Ask Vis.js directly for the edge data
                        const clickedEdge = edgesDataSet.get(edgeId);
                        
                        if (clickedEdge) {
                            let html = `<div class="prop-row"><span class="prop-key">Relationship:</span> <span class="prop-val">${clickedEdge.label || 'Connection'}</span></div>`;
                            if (clickedEdge.props && Object.keys(clickedEdge.props).length > 0) {
                                for (const [key, value] of Object.entries(clickedEdge.props)) {
                                    html += `<div class="prop-row"><span class="prop-key">${key}:</span> <span class="prop-val">${value}</span></div>`;
                                }
                            } else {
                                html += `<div style="color: #aaa; margin-top: 5px;">(No extra properties on this connection)</div>`;
                            }
                            infoBox.innerHTML = html;
                        }
                    } else {
                        infoBox.innerHTML = '<div style="color: #aaa;">Click on any node (circle) or relationship (arrow) to see its properties here.</div>';
                    }
                });
            }
            drawGraph();
        </script>
    </body>
    </html>
    """
    return html_content