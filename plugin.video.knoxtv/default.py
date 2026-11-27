import sys
import xbmcgui
import xbmcplugin

HANDLE = int(sys.argv[1])

PELICULAS = [
    {
        "titulo": "Regreso al Futuro (1985)",
        "url": "https://googleapis.com",
        "poster": "https://wikimedia.org",
        "sinopsis": "Marty McFly viaja accidentalmente al ano 1955 en un DeLorean modificado por el cientifico Doc Brown.",
        "anio": 1985
    }
]

def listar_peliculas():
    for peli in PELICULAS:
        item = xbmcgui.ListItem(label=peli["titulo"])
        item.setArt({"poster": peli["poster"], "thumb": peli["poster"]})
        item.setInfo("video", {
            "title": peli["titulo"],
            "plot": peli["sinopsis"],
            "year": peli["anio"],
            "mediatype": "movie"
        })
        item.setProperty("IsPlayable", "true")
        xbmcplugin.addDirectoryItem(handle=HANDLE, url=peli["url"], listitem=item, isFolder=False)
    xbmcplugin.endOfDirectory(HANDLE)

if __name__ == "__main__":
    listar_peliculas()
