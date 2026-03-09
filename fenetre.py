from tkinter import *
import bdd_films as bdd
from tkinter import messagebox
from tkinter.filedialog import askopenfilename
from PIL import Image, ImageTk
import subprocess

nb_film_vu = 0
title_films_vu = []

########## COMPILER ET EXECUTER UN FICHIER C ##########
def run_c_file(file_path):
        try:
            # Compile the C file
            compile_process = subprocess.run(["gcc", file_path, "-o", "output"], check=True, text=True, capture_output=True)
            print("Compilation successful")
            
            # Run the compiled file
            run_process = subprocess.run(["./output"], check=True, text=True, capture_output=True)
            print("Execution output:\n", run_process.stdout)
        except subprocess.CalledProcessError as e:
            print("An error occurred:\n", e.stderr)

########## img et titre romance ##########
def rom ():
    img_rom = []
    title_rom = []
    i=0
    while len(title_rom)<10:
        if bdd.films[i].genre == "romance" and bdd.films[i].name not in title_rom:
            img_rom.append(bdd.imgs[i])
            title_rom.append(bdd.names[i])
        i=i+1
    return img_rom, title_rom

########## img et titre comedie ##########
def com ():
    img_comedie = []
    titre_comedie = []
    i=1
    while len(titre_comedie)<10:
        if bdd.films[i].genre == "comedie" and bdd.films[i].name not in titre_comedie:
            img_comedie.append(bdd.imgs[i])
            titre_comedie.append(bdd.names[i])
        i=i+1
    return img_comedie, titre_comedie

########## img et titre action ##########
def act ():
    img_act = []
    titre_act = []
    i=1
    while len(titre_act)<10:
        if bdd.films[i].genre == "action" and bdd.films[i].name not in titre_act:
            img_act.append(bdd.imgs[i])
            titre_act.append(bdd.names[i])
        i=i+1
    return img_act, titre_act

########## img et titre science fiction ##########
def sf ():
    img_sf = []
    title_sf = []
    i=1
    while len(title_sf)<10:
        if bdd.films[i].genre == "science fiction" and bdd.films[i].name not in title_sf:
            img_sf.append(bdd.imgs[i])
            title_sf.append(bdd.names[i])
        i=i+1
    return img_sf, title_sf

########## img et titre horreur ##########
def hor ():
    img_hor = []
    title_hor = []
    i=1
    while len(title_hor)<10:
        if bdd.films[i].genre == "horreur" and bdd.films[i].name not in title_hor:
            img_hor.append(bdd.imgs[i])
            title_hor.append(bdd.names[i])
        i=i+1
    return img_hor, title_hor

########## img et titre animation ##########
def ani ():
    img_ani = []
    title_ani = []
    i=1
    while len(title_ani)<10:
        if bdd.films[i].genre == "anime" and bdd.films[i].name not in title_ani:
            img_ani.append(bdd.imgs[i])
            title_ani.append(bdd.names[i])
        i=i+1
    return img_ani, title_ani

########## img et titre sport ##########
def spo ():
    img_spo = []
    titre_spo = []
    i=1
    while len(titre_spo)<10:
        if bdd.films[i].genre == "sport" and bdd.films[i].name not in titre_spo:
            img_spo.append(bdd.imgs[i])
            titre_spo.append(bdd.names[i])
        i=i+1
    return img_spo, titre_spo

########## img et titre histoire ##########
def his ():
    img_his = []
    titre_his = []
    i=1
    while len(titre_his)<10:
        if bdd.films[i].genre == "historique" and bdd.films[i].name not in titre_his:
            img_his.append(bdd.imgs[i])
            titre_his.append(bdd.names[i])
        i=i+1
    return img_his, titre_his

########## TRI_realisateurs_par_nom_de_famille ##########
realisateurs = sorted(set(bdd.realisateurs), key=lambda x: x.split()[-1])

########## meilleurs_films ##########
meilleurs_note = sorted(bdd.notes, reverse=True)   
meil_film=[]
img_meilleurs_films = []

j=0
while len(meil_film)<10:
    for i in range(len(bdd.films)):
        if( bdd.notes[i]==meilleurs_note[j]) & (bdd.names[i] not in meil_film):
            meil_film.append(bdd.names[i])
            img_meilleurs_films.append(bdd.imgs[i])
    j=j+1
  
########## MENU ##########
def create_menu_bar(main):
        menu_bar = Menu(main)
        main.config(menu=menu_bar)

        mymovie_menu = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="MyMovie", menu=mymovie_menu)
        mymovie_menu.add_command(label="Accueil", command=lambda: open_main_frame(main))

        realisateurs_menu = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Realisateurs", menu=realisateurs_menu)
        for realisateur in realisateurs:
            realisateurs_menu.add_command(label=realisateur,command=lambda r=realisateur: show_films_by_realisateur(r) )

        genres_menu = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Genres", menu=genres_menu)
        genres = sorted(set(bdd.genres))
        for genre in genres:
            genres_menu.add_command(label=genre, command=lambda g=genre: show_film_genre(g))
        
        ajout_film_menu = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Ajouter un film", menu=ajout_film_menu)
        ajout_film_menu.add_command(label="Ajouter un film", command=lambda: ajout_film())
        
        panier = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="panier", menu=panier)
        panier.add_command(label="Votre panier", command=lambda: votre_panier())
        
        exit_menu = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Exit", menu=exit_menu)
        exit_menu.add_command(label="Quitter", command=main.quit)
        
        return menu_bar

###########  def telecharger un film ###########
def telecharger_film(title):
    for widget in main.winfo_children():
        widget.destroy()
    
    create_menu_bar(main)
    film_frame = Frame(main, bg="dark grey")
    film_frame.pack(fill="both", expand="yes")
    i = 0
    while bdd.names[i] != title:
        i += 1
    img = Image.open(bdd.imgs[i])  
    img = img.resize((300, 450))
    img = ImageTk.PhotoImage(img)
    
    img_label = Label(film_frame, image=img, bg="dark grey")
    img_label.image = img
    img_label.pack(pady=20)
    
    title_label = Label(film_frame, text=bdd.names[i], font=("Arial", 20), fg="purple", bg="dark grey")
    title_label.pack(pady=10)
    
    price_label = Label(film_frame, text=f"Prix: {bdd.prices[i]}€", font=("Arial", 16), fg="purple", bg="dark grey")
    price_label.pack(pady=10)
    
    title = bdd.names[i]
    download_button = Button(film_frame, text="Visualiser", command=lambda: film_vu(title))
    download_button.pack(pady=10)

###########  def afficher les films d'un realisateur ###########
def show_films_by_realisateur(realisateur):
    for widget in main.winfo_children():
        widget.destroy()
    
    menu_bar = create_menu_bar(main)
    
    films = [bdd.films[i] for i in range(len(bdd.realisateurs)) if bdd.realisateurs[i] == realisateur]
    if not films:
        messagebox.showinfo("Information", f"Aucun film trouvé pour le réalisateur {realisateur}")
        return

    films_window = LabelFrame(main, text=f"Films de {realisateur}", padx=5, pady=5)
    films_window.pack(fill="both", expand="yes")
    
    films_frame = Frame(films_window)
    films_frame.pack(fill="both", expand="yes")
    
    img = [bdd.imgs[i] for i in range(len(bdd.realisateurs)) if bdd.realisateurs[i] == realisateur]
    title = [bdd.names[i] for i in range(len(bdd.realisateurs)) if bdd.realisateurs[i] == realisateur]
    
    for i in range(len(films)):
        film_img = Image.open(img[i])
        film_img = film_img.resize((250, 325))
        film_img = ImageTk.PhotoImage(film_img)
        img_label = Label(films_frame, image=film_img)
        img_label.image = film_img
        img_label.grid(row=0, column=i, padx=15, pady=10) 
        img_label.bind("<Button-1>", lambda e, title=title[i]: telecharger_film(title))
        
        title_label = Label(films_frame, text=title[i], font=("Arial", 14, "bold"))
        title_label.grid(row=1, column=i, padx=15, pady=10)
        title_label.bind("<Button-1>", lambda e, title=title[i]: telecharger_film(title))
        title_label.config(anchor="center")
    
    films_frame.grid_columnconfigure(tuple(range(len(films))), weight=1)
    films_frame.grid_rowconfigure(0, weight=1)
    films_frame.grid_rowconfigure(1, weight=1)

###########  def telecharger un film ###########
def film_vu(title):
    print(f"Le film {title} a été visualisé")
    global nb_film_vu, title_films_vu
    with open("film_vu.txt", "w") as file:
        file.write(f"{title}\n")
    nb_film_vu += 1
    title_films_vu.append(title)
    messagebox.showinfo("Information", f"Le film {title} a été ajouté au panier")
    run_c_file("test_c2.c")

    return nb_film_vu, title_films_vu

########## le panier ##########
def votre_panier():
    for widget in main.winfo_children():
        widget.destroy()
    
    menu_bar = create_menu_bar(main)
    
    panier_frame = LabelFrame(main, text="Votre panier", padx=5, pady=5)
    panier_frame.pack(fill="both", expand="yes")
    
    if nb_film_vu == 0:
        messagebox.showinfo("Information", "Votre panier est vide")
        return
    
    panier_films_frame = Frame(panier_frame)
    panier_films_frame.pack(fill="both", expand="yes")
    
    total_price = 0
    for i in range(nb_film_vu):
        film_index = bdd.names.index(title_films_vu[i])
        film_img = Image.open(bdd.imgs[film_index])
        film_img = film_img.resize((150, 225))
        film_img = ImageTk.PhotoImage(film_img)
        img_label = Label(panier_films_frame, image=film_img)
        img_label.image = film_img
        img_label.grid(row=0, column=i, padx=15, pady=10) 
        
        title_label = Label(panier_films_frame, text=title_films_vu[i])
        title_label.grid(row=1, column=i, padx=15, pady=10)
        title_label.config(anchor="center")
        
        price = bdd.prices[film_index]
        price_label = Label(panier_films_frame, text=f"Prix: {price}€")
        price_label.grid(row=2, column=i, padx=15, pady=10)
        price_label.config(anchor="center")
        
        total_price += price
    
    panier_films_frame.grid_columnconfigure(tuple(range(nb_film_vu)), weight=1)
    panier_films_frame.grid_rowconfigure(0, weight=1)
    panier_films_frame.grid_rowconfigure(1, weight=1)
    panier_films_frame.grid_rowconfigure(2, weight=1)
    
    total_price_label = Label(panier_films_frame, text=f"Prix total: {total_price}€", font=("Arial", 14, "bold"))
    total_price_label.grid(row=3, column=0, columnspan=nb_film_vu, pady=20)
    total_price_label.config(anchor="center")

###########  def feneetre principale ###########
def open_main_frame(main):
    for widget in main.winfo_children():
        widget.destroy()
    
    menu_bar = create_menu_bar(main)
    
    main_frame = Frame(main, bg="dark grey")
    main_frame.pack(fill="both", expand="yes")
    
    ######### TITRE #########
    titre = Label(main_frame, text="Bienvenue sur MyMovie", font=("Arial", 30), fg="purple" ,bg="dark grey")
    titre.pack(fill="x", side="top", pady=20)
    
    ######### SECTION MEILLEURS FILMS #########
    section_meilleurs_films = open_meilleurs_films(main_frame)
    section_meilleurs_films.pack(fill="x", side="top", pady=20)
    
    
    ######### SECTION FILMS SUGGERES #########
    section_films_suggeres = open_film_suggere(main_frame)
    section_films_suggeres.pack(fill="x", side="top")
    
    ######### SECTION FILMS PAR GENRE ##########
    section_films_genre = open_film_genre(main_frame)
    section_films_genre.pack(fill="x", side="top", pady=20)
        
    return main_frame

###########  def ouvrir un meilleur_film ###########
def open_meilleurs_films(main_frame):
    meilleurs_films_frame = LabelFrame(main_frame, text="Voici les films les mieux notés", padx=5, pady=5)
    meilleurs_films_frame.pack(fill="both", side="top")
    for i in range(10):
        img = Image.open(img_meilleurs_films[i])
        img = img.resize((100, 150))
        img = ImageTk.PhotoImage(img)
        img_label = Label(meilleurs_films_frame, image=img)
        img_label.image = img
        img_label.grid(row=0, column=i, padx=15)
        img_label.bind("<Button-1>", lambda e, title=meil_film[i]: telecharger_film(title))
        
        title_label = Label(meilleurs_films_frame, text=meil_film[i])
        title_label.grid(row=1, column=i, padx=15)
        title_label.bind("<Button-1>", lambda e, title=meil_film[i]: telecharger_film(title))

    return meilleurs_films_frame

###########  def ouvrir un film suggere ###########
def open_film_suggere(main_frame):
    film_suggere_frame = LabelFrame(main_frame, text="Ces film pourraient vous intéresser", padx=5, pady=5)
    film_suggere_frame.pack(fill="both", side="top")
    if nb_film_vu == 0:
        for i in range(10):
            img = Image.open(img_meilleurs_films[i])
            img = img.resize((100, 150))
            img = ImageTk.PhotoImage(img)
            img_label = Label(film_suggere_frame, image=img)
            img_label.image = img
            img_label.grid(row=0, column=i, padx=15)
            img_label.bind("<Button-1>", lambda e, title=meil_film[i]: telecharger_film(title))
        
            title_label = Label(film_suggere_frame, text=meil_film[i])
            title_label.grid(row=1, column=i, padx=15)
            title_label.bind("<Button-1>", lambda e, title=meil_film[i]: telecharger_film(title))
    else:
        with open("recommendations.txt", "r") as file:
            recommended_titles = file.read().splitlines()
        
        for title in recommended_titles:
            if title in bdd.names:
                film_index = bdd.names.index(title)
                img = Image.open(bdd.imgs[film_index])
                img = img.resize((100, 150))
                img = ImageTk.PhotoImage(img)
                img_label = Label(film_suggere_frame, image=img)
                img_label.image = img
                img_label.grid(row=0, column=recommended_titles.index(title), padx=15)
                img_label.bind("<Button-1>", lambda e, title=title: telecharger_film(title))
                
                title_label = Label(film_suggere_frame, text=title)
                title_label.grid(row=1, column=recommended_titles.index(title), padx=15)
                title_label.bind("<Button-1>", lambda e, title=title: telecharger_film(title))
    return film_suggere_frame

###########  def ouvrir un film par genre ###########
def open_film_genre(main_frame):
    film_genre_frame = LabelFrame(main_frame, text="Films pour votre genre", padx=5, pady=5)
    film_genre_frame.pack(fill="both", side="top")
    user_genre = ""
    with open("utilisateurs_py.txt", "r") as file:
        user_data = file.readline().split(";")
        user_genre = user_data[3].strip()

    if user_genre:
        films = [bdd.films[i] for i in range(len(bdd.genres)) if user_genre in bdd.genres[i]]
        if not films:
            messagebox.showinfo("Information", f"Aucun film trouvé pour le genre {user_genre}")
            return

        if user_genre == "comedie":
            img, title = com()
        elif user_genre == "romance":
            img, title = rom()
        elif user_genre == "action":
            img, title = act()
        elif user_genre == "science fiction":
            img, title = sf()
        elif user_genre == "horreur":
            img, title = hor()
        elif user_genre == "anime":
            img, title = ani()
        elif user_genre == "sport":
            img, title = spo()
        elif user_genre == "historique":
            img, title = his()

        for i in range(min(10, len(img))):
            film_img = Image.open(img[i])
            film_img = film_img.resize((110, 150))
            film_img = ImageTk.PhotoImage(film_img)
            img_label = Label(film_genre_frame, image=film_img)
            img_label.image = film_img
            img_label.grid(row=0, column=i, padx=15)
            img_label.bind("<Button-1>", lambda e, title=title[i]: telecharger_film(title))

            title_label = Label(film_genre_frame, text=title[i])
            title_label.grid(row=1, column=i, padx=15)
            title_label.bind("<Button-1>", lambda e, title=title[i]: telecharger_film(title))
    
    return film_genre_frame

########## def afficher films par genre ##########
def show_film_genre(genre):
        for widget in main.winfo_children():
            widget.destroy()
        
        menu_bar = create_menu_bar(main)
        
        films = [bdd.films[i] for i in range(len(bdd.genres)) if genre in bdd.genres[i]]
        if not films:
            messagebox.showinfo("Information", f"Aucun film trouvé pour le genre {genre}")
            return

        films_window = LabelFrame(main, text=f"Films de genre {genre}", padx=5, pady=5)
        films_window.pack(fill="both", expand="yes")
        
        films_frame = Frame(films_window)
        films_frame.pack(fill="both", expand="yes")
        
        if genre == "comedie":
            img, title = com()
        elif genre == "romance":
            img, title = rom()
        elif genre == "action":
            img, title = act()
        elif genre == "science fiction":
            img, title = sf()
        elif genre == "horreur":
            img, title = hor()
        elif genre == "anime":
            img, title = ani()
        elif genre == "sport":
            img, title = spo()
        elif genre == "historique":
            img, title = his()
        
        for i in range(min(10, len(img))):
            film_img = Image.open(img[i])
            film_img = film_img.resize((150, 225))
            film_img = ImageTk.PhotoImage(film_img)
            img_label = Label(films_frame, image=film_img)
            img_label.image = film_img
            img_label.grid(row=0, column=i, padx=15, pady=10) 
            img_label.bind("<Button-1>", lambda e, title=title[i]: telecharger_film(title))
            
            title_label = Label(films_frame, text=title[i])
            title_label.grid(row=1, column=i, padx=15, pady=10)
            title_label.bind("<Button-1>", lambda e, title=title[i]: telecharger_film(title))
            title_label.config(anchor="center")
        
        films_frame.grid_columnconfigure(tuple(range(min(10, len(img)))), weight=1)
        films_frame.grid_rowconfigure(0, weight=1)
        films_frame.grid_rowconfigure(1, weight=1)

########## Ajout film ##########   les ajouter dans un file text
def ajout_film():
    for widget in main.winfo_children():
        widget.destroy()
    
    menu_bar = create_menu_bar(main)
    
    ajout_film_frame = LabelFrame(main, text="Ajouter un film", padx=5, pady=5)
    ajout_film_frame.pack(fill="both", expand="yes")
    
    film_name_label = Label(ajout_film_frame, text="Nom du film")
    film_name_label.pack(pady=5)
    film_name_entry = Entry(ajout_film_frame)
    film_name_entry.pack(pady=5)
    
    film_director_label = Label(ajout_film_frame, text="Nom du realisateur")
    film_director_label.pack(pady=5)
    film_director_entry = Entry(ajout_film_frame)
    film_director_entry.pack(pady=5)
    
    film_year_label = Label(ajout_film_frame, text="Année de sortie")
    film_year_label.pack(pady=5)
    film_year_entry = Entry(ajout_film_frame)
    film_year_entry.pack(pady=5)
    
    film_genre_label = Label(ajout_film_frame, text="Genre du film")
    film_genre_label.pack(pady=5)
    film_genre_entry = Entry(ajout_film_frame)
    film_genre_entry.pack(pady=5)
    
    film_time_label = Label(ajout_film_frame, text="Durée du film")
    film_time_label.pack(pady=5)
    film_time_entry = Entry(ajout_film_frame)
    film_time_entry.pack(pady=5)
    
    film_rating_label = Label(ajout_film_frame, text="Note du film")
    film_rating_label.pack(pady=5)
    film_rating_entry = Entry(ajout_film_frame)
    film_rating_entry.pack(pady=5)
    
    film_actor_label = Label(ajout_film_frame, text="Ajouter l'acteur 1")
    film_actor_label.pack(pady=5)
    film_actor_entry = Entry(ajout_film_frame)
    film_actor_entry.pack(pady=5)
    
    film_actor2_label = Label(ajout_film_frame, text="Ajouter l'acteur 2")
    film_actor2_label.pack(pady=5)
    film_actor2_entry = Entry(ajout_film_frame)
    film_actor2_entry.pack(pady=5)
    
    film_actor3_label = Label(ajout_film_frame, text="Ajouter l'acteur 3")
    film_actor3_label.pack(pady=5)
    film_actor3_entry = Entry(ajout_film_frame)
    film_actor3_entry.pack(pady=5)
    
    film_img_label = Label(ajout_film_frame, text="Chemin de l'image")
    film_img_label.pack(pady=5)
    film_img_entry = Entry(ajout_film_frame)
    film_img_entry.pack(pady=5)
    
    ajout_button = Button(ajout_film_frame, text="Ajouter", command=lambda:  add_film(film_name_entry.get(), film_year_entry.get(), film_time_entry.get(), film_genre_entry.get(), film_director_entry.get(), film_img_entry.get(), film_rating_entry.get(), film_actor_entry.get(), film_actor2_entry.get(), film_actor3_entry.get()))
    ajout_button = Button(ajout_film_frame, text="Ajouter", command=lambda: [add_film(film_name_entry.get(), film_year_entry.get(), film_time_entry.get(), film_genre_entry.get(), film_director_entry.get(), film_img_entry.get(), film_rating_entry.get(), film_actor_entry.get(), film_actor2_entry.get(), film_actor3_entry.get()), messagebox.showinfo("Information", f"Le film {film_name_entry.get()} a été ajouté avec succès")])
    ajout_button.pack(pady=5)

########## Ajout film ##########
def add_film(name, year, time, genre, realisateur, img, note, actor1, actor2, actor3):
    bdd.names.append(name)
    bdd.years.append(int(year))
    bdd.times.append(int(time))
    bdd.genres.append(genre)
    bdd.realisateurs.append(realisateur)
    bdd.imgs.append(img)
    bdd.notes.append(int(note))
    bdd.actors.append(actor1)
    bdd.actors.append(actor2)
    bdd.actors.append(actor3)
    
    print(f"Le film {name} a été ajouté avec succès")
    return name

########## Creer utilisateurs ########
def creer_utilisateurs():
    for widget in main.winfo_children():
        widget.destroy()
    
    creer_utilisateurs_frame = LabelFrame(main, text="Créer un compte", padx=5, pady=5)
    creer_utilisateurs_frame.pack(fill="both", expand="yes")
    
    user_name_label = Label(creer_utilisateurs_frame, text="Nom d'utilisateur")
    user_name_label.pack(pady=5)
    user_name_entry = Entry(creer_utilisateurs_frame)
    user_name_entry.pack(pady=5)
    
    user_director_label = Label(creer_utilisateurs_frame, text="Réalisateur prefere")
    user_director_label.pack(pady=5)
    user_director_entry = Entry(creer_utilisateurs_frame)
    user_director_entry.pack(pady=5)
    
    user_actor_label = Label(creer_utilisateurs_frame, text="Acteur prefere")
    user_actor_label.pack(pady=5)
    user_actor_entry = Entry(creer_utilisateurs_frame)
    user_actor_entry.pack(pady=5)
    
    user_genre_label = Label(creer_utilisateurs_frame, text="Genre de films préférés (un seul choix)")
    user_genre_label.pack(pady=5)
    
    genres = ["comedie", "romance", "action", "science fiction", "horreur", "anime", "sport", "historique"]
    user_genre_vars = {genre: IntVar() for genre in genres}
    
    for genre in genres:
        genre_checkbutton = Checkbutton(creer_utilisateurs_frame, text=genre, variable=user_genre_vars[genre])
        genre_checkbutton.pack(anchor="center")
    
    def get_selected_genres():
        selected_genres = [genre for genre, var in user_genre_vars.items() if var.get() == 1]
        return ', '.join(selected_genres)
    
    creer_button = Button(creer_utilisateurs_frame, text="soumettre", command=lambda: [ecrire_utilisateur(user_name_entry.get(), user_director_entry.get(), user_actor_entry.get(), get_selected_genres()), open_main_frame(main)])
    creer_button.pack(pady=5)
    
########## Ecrire utilisateur ##########
def ecrire_utilisateur(user_name, user_director, user_actor, user_genre):
    with open("utilisateurs_py.txt", "w") as file:
        file.write(f"{user_name};{user_director};{user_actor};{user_genre}\n")
    messagebox.showinfo("Information", f"L'utilisateur {user_name} a été ajouté avec succès")
    run_c_file("test_c.c")
    


######### FENETRE PCP #########
main = Tk()
main.title("My movie")                                                    # titre de la fenetre
main.iconbitmap("icone.ico")                                              # icone de la fenetre
main.attributes('-fullscreen', True)                                       # plein ecran
main.bind('<Escape>',lambda e: main.destroy())                              # touche echap pour quitter
main.resizable(width=False, height=False)                                   # fenetre non redimensionnable
main.configure(bg="grey")                                                  # couleur de fond de la fenetre

creer_utilisateurs()
main.mainloop()

welcome = open_main_frame(main)
nb_film_vu = 0

### ajouter films les plus vendus
