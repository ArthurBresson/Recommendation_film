import random

class film:
  
  def __init__(self, name,director, year, genre, time, rating, actor1, actor2, actor3, img):
    self.director = director
    self.year = year
    self.genre = genre
    self.time = time
    self.rating = rating
    self.actors = []
    self.name = name
    self.img = img
    self.price = random.randint(10, 20)
    self.actors.append(actor1)
    self.actors.append(actor2)
    self.actors.append(actor3)

films=[]

##########  tri films ##########
names= []
realisateurs= []
annees= []
genres= []
durees= []
notes= []
actors= []
imgs= []
prices= []

####### ROMANCE
films.append(film ('Titanic','James Cameron', 1997, 'romance', 195, 7.9, 'Leonardo DiCaprio', 'Kate Winslet','Billy Zane', 'img/titanic.jpg' ))
films.append(film ('Pretty Woman','Garry Marshall', 1990, 'romance', 119 , 7.1,' Richard Gere', 'Julia Roberts', 'Jason Alexander', 'img/pretty_wo.jpg'))
films.append(film ('Notting Hill','Roger Michell', 1999, 'romance', 124 , 7.9, 'Hugh Grant', 'Julia Roberts', 'Rhys Ifans', 'img/nott_hill.jpg' ))
films.append(film ('A Star Is Born','Bradley Cooper', 2018, 'romance', 136 , 7.6, 'Bradley Cooper', 'Lady Gaga', 'Sam Elliott', 'img/star_born.jpg' ))
films.append(film ('Mr. & Mrs. Smith','Doug Liman', 2005, 'romance', 120 , 6.5, 'bratt Pitt', 'Angelina Jolie', 'Vince Vaughn', 'img/smith.jpg'))
films.append(film ('Darty Dancing','Emile Ardolino', 1987, 'romance', 100 , 7, 'Patrick Swayze', 'Jennifer Grey', 'Jerry Orbach', 'img/darty_danc.jpg' ))
films.append(film ('Call Me By Your Name','Luca Guadagnino', 2018, 'romance', 131, 8.4, 'Armie Hammer', 'Timothée Chalamet','Michael Stuhlbarg', 'img/call_name.jpg' ))
films.append(film ('Nos Etoiles Contraires','Josh Boone', 2014, 'romance', 126, 8.1, 'Shailene Woodley', 'Ansel Elgort','Nat Wolff', 'img/etoiles_contraires.jpg' ))
films.append(film ('Purple Hearts','Elizabeth Allen Rosenbaum', 2022, 'romance', 122, 7.8, 'Nicholas Galitzine', 'Sofia Carson','Chosen Jacobs', 'img/purple_hearts.jpg' ))
films.append(film ('Ghost',' Jerry Zucker', 1990, 'romance', 126, 7.8, 'Patrick Swayze', 'Demi Moore','Whoopi Goldberg', 'img/ghost.jpg' ))

####### COMEDIE
films.append(film ('Le diner de cons','Francis Veber', 1998, 'comedie', 80 , 7.7, 'Thierry Lhermitte', 'Jacques Villeret', 'Francis Huster', 'img/dinner_con.png'))
films.append(film ('Les Visiteurs','Jean-Marie Poiré', 1993, 'comedie', 107, 7, 'Jean Reno', 'Christian Clavier', 'Valérie Lemercier', 'img/visiteurs.jpg'))
films.append(film ('Very Bad Trip','Todd Phillips', 2009, 'comedie', 100, 7.7, 'Bradley Cooper', 'Ed Helms', 'Zach Galifianakis', 'img/very_bad_trip.jpg'))
films.append(film ('Le Prenom','Matthieu Delaporte', 2012, 'comedie', 109, 7.3, 'Patrick Bruel', 'Valérie Benguigui', 'Charles Berling', 'img/prenom.jpg'))
films.append(film ('Les Bronzes',' Patrice Leconte', 1979, 'comedie', 97, 7.2, 'Michel Blanc', 'Gérard Jugnot', 'Josiane Balasko', 'img/bronzes.jpg'))
films.append(film ('Back to school','Malcolm D. Lee', 2018, 'comedie', 112, 8.6, ' Kevin Hart', 'Tiffany Haddish','Rob Riggle', 'img/back_school.jpg'))
films.append(film ('Agents presque secrets','Rawson Marshall Thurber', 2016, 'comedie', 107, 6.2, 'Kevin Hart', 'Dwayne Johnson', 'Amy Ryan', 'img/agents_secrets.jpg'))
films.append(film ('Me time : enfin seul ?','John Hamburg', 2022, 'comedie', 101, 7.9, 'Kevin Hart', 'Mark Wahlberg', 'Regina Hall', 'img/me_time.jpg'))
films.append(film ('Braquage à l’ancienne','Zach Braff', 2017, 'comedie', 96, 6.8, 'Morgan Freeman', 'Michael Caine', 'Alan Arkin', 'img/braquage_ancienne.jpg'))
films.append(film ('Les UnderDoggs','Charles Stone III', 2024, 'comedie', 98, 5.6, 'Snoop Dogg', 'Tika Sumpter', 'Jonigan Booth', 'img/underdoggs.jpg'))

####### ACTION
films.append(film ('Jason Bourne','Paul Greengrass', 2016, 'action', 123, 6.8, 'Matt Damon', 'Tommy Lee Jones', 'Alicia Vikander', 'img/bourne.jpg'))
films.append(film ('Mission: Impossible – Dead Reckoning Part One','Brian De Palma', 2023, 'action', 163 , 7.8, 'Tom Cruise', 'Hayley Atwell', 'Ving Rhames', 'img/mission_impossible.jpg'))
films.append(film ('Gladiator',' Ridley Scott', 2000, 'action', 155, 8.5, 'Russell Crowe', 'Joaquin Phoenix', 'Connie Nielsen', 'img/gladiator.jpg'))
films.append(film ('En plein vol','F. Gary Gray', 2024, 'action', 106, 7.9, 'Kevin Hart', 'Gugu Mbatha-Raw', 'Vincent D Onofrio', 'img/plein_vol.jpg'))
films.append(film ('Fast and furious X','Louis Leterrier', 2023, 'action', 141, 5.8, 'Vin Diesel','Michelle Rodriguez', 'Jason Momoa', 'img/fast.jpg'))
films.append(film ('The Takeover',' Annemarie van de Mond', 2022, 'action', 97, 4.1,'Holly Mae Brood', 'Geza Weisz', 'Frank Lammers', 'img/takeover.jpg'))
films.append(film ('Soixante minute','Oliver Kienle', 2024, 'action', 89, 4.8,'Emilio Sakraya', 'Dennis Mojen', 'Marie Mouroum', 'img/minutes.jpg'))
films.append(film ('Suicide squad','David Ayer', 2016, 'action', 123, 5 ,'Margot Robbie', 'Will Smith', 'Jared Leto', 'img/suicide.jpg'))
films.append(film ('Tyler rake','Sam Hargrave', 2020, 'action', 118, 7.9, 'Chris Hemsworth', 'Rudhraksh', 'Randeep Hooda', 'img/tyler.jpg'))
films.append(film ('Creed','Ryan Coogler', 2016, 'action', 98, 5.6, 'Michael B. Jordan', 'Sylvester Stallone', 'Tessa Thompson', 'img/creed.jpg'))

####### SCIENCE FICTION
films.append(film ('Star Wars: The Force Awakens','J.J. Abrams', 2015, 'science fiction', 138, 7.8, 'Daisy Ridley', 'John Boyega', 'Harrison Ford', 'img/star_wars.jpg'))
films.append(film ('The Lord of the Rings','Peter Jackson', 2003, 'science fiction', 201, 9, 'Elijah Wood', 'Viggo Mortensen', 'Ian McKellen', 'img/seign_anneau.jpg'))
films.append(film ('Godzilla vs Kong','Adam Wingard', 1902197, 'science fiction', 114, 5.2,'Alexander Skarsgård', 'Millie Bobby Brown', 'Rebecca Hall', 'img/god_kong.jpg'))
films.append(film ('Venom','Ruben Fleischer', 2018, 'science fiction', 112, 6.2,'Tom Hardy', 'Michelle Williams', 'Riz Ahmed', 'img/venom.jpg'))
films.append(film ('Ninja turtles 2','Dave Green', 2016, 'science fiction', 113, 5.6, 'Megan Fox', 'Stephen Amell', 'Noel Fisher', 'img/ninja_turtle_2.jpg'))
films.append(film ('Spaceman','Johan Renck', 2024, 'science fiction', 107, 4.8,' Adam Sandler', 'Carey Mulligan', 'Paul Dano', 'img/spaceman.jpg'))
films.append(film ('Code 8','Jeff Chan', 2020, 'science fiction', 98, 5.8,'Stephen Amell', 'Robbie Amell', 'Laysla De Oliveira', 'img/code_8.jpg'))
films.append(film ('Transformers','Michael Bay', 2007, 'science fiction', 144, 6.2,'Shia LaBeouf', 'Megan Fox', 'Josh Duhamel', 'img/transformers.jpg'))
films.append(film ('Endgame','Joe Russo', 2019, 'science fiction', 181, 8.4,'Robert Downey Jr.', 'Chris Evans', 'Mark Ruffalo', 'img/endgame.jpg'))
films.append(film ('Ready Player One','Steven Spielberg', 2018, 'science fiction', 140, 8.4,'Tye Sheridan', 'Olivia Cooke', 'Ben Mendelsohn', 'img/ready_player_one.jpg'))


####### HORREUR
films.append(film ('it','Andy Muschietti', 2017, 'horreur', 135, 7.3, 'Jaeden Martell', 'Bill Skarsgård', 'Finn Wolfhard', 'img/it.jpg'))
films.append(film ('Annabelle','John R. Leonetti', 2014, 'horreur', 99, 5.4, 'Annabelle Wallis', 'Ward Horton', 'Alfre Woodard', 'img/annabelle.jpg'))
films.append(film ('Alien','Ridley Scott', 1979, 'horreur', 177, 8.5, 'Sigourney Weaver', 'Tom Skerritt', 'John Hurt', 'img/alien.jpg'))
films.append(film ('Le retour de Chucky','Don Mancini', 2017, 'horreur', 195, 7.9, 'Fiona Dourif', 'Alex Vincent', 'Brad Dourif', 'img/chucky.jpg'))
films.append(film ('The delivrance','Lee Daniels', 2024, 'horreur', 112, 7.9, 'Andra Day', 'Glenn Close', 'Omar Epps', 'img/the_deliverance.jpg'))
films.append(film ('Get out','Jordan Peele', 2017, 'horreur', 104, 7.9, 'Daniel Kaluuya', 'Allison Williams', 'Catherine Keener', 'img/get_out.jpg'))
films.append(film ('American Nightmare','James DeMonaco', 2013, 'horreur', 85, 7.9, 'Ethan Hawke', 'Lena Headey', 'Max Burkholder', 'img/american_nithmare.jpg'))
films.append(film ('Action ou vérité','Jeff Wadlow', 2018, 'horreur', 100, 7.9, 'Lucky Hale', 'Tyler Posey', 'Violett Beane', 'img/actoin_ou_verite.jpg'))
films.append(film ('Massacre à la tronçonneuse','David Blue Garcia', 2022, 'horreur', 83, 7.9, 'Sarah Yarkin', 'Elsie Fisher', 'Mark Burnham', 'img/massacre.jpg'))
films.append(film ('The babysitter killer queen','McG', 2020, 'horreur', 102, 7.9, 'Judah Lewis', 'Jenna Ortega', 'Andrew Bachelor', 'img/babysitter.jpg'))


####### ANIME
films.append(film ('La-Haut','Pete Docter', 2009, 'anime', 96, 8.3, 'Edward Asner', 'Christopher Plummer', 'Jordan Nagai', 'img/la_haut.jpg'))
films.append(film ('cars','John Lasseter', 2006, 'anime', 96, 7.6, 'Guillaume Canet', 'Owen Wilson', 'Bernard-Pierre', 'img/cars.jpg'))
films.append(film ('Le Roi Lion','Roger Allers', 1994, 'anime', 89, 9, 'Emmanuel Curtil', 'Matthew Broderick', 'Dimitri Rougeul', 'img/lion.jpg'))
films.append(film ('Akira','Katsuhiro Ôtomo', 1997, 'anime', 124, 8.2, 'Mitsuo Iwata', 'Nozomu Sasaki', 'Mami Koyama', 'img/akira.jpg'))  
films.append(film ('Shrek',' Andrew Adamson', 2001, 'anime', 89, 8.4, 'Alain Chabat', 'Mike Myers', 'Med Hondo', 'img/shrek.jpg'))
films.append(film ('Doraemon et Moi','Takashi Yamazaki', 2021, 'anime', 95, 7.9, 'Wasabi Mizuta', 'Megumi Ōhara', 'Yumi Kakazu', 'img/doraemon-et-moi-affiche.jpg')) 
films.append(film ('Mon voisin totoro','Hayao Miyazaki', 11999, 'anime', 87, 8.6, 'Chika Sakamoto', 'Noriko Hidaka', 'Shigesato Itoi', 'img/totoro.jpg'))
films.append(film ('Pokémon Mewtwo contre-attaque','Motonori Sakakibara', 2020, 'anime', 96, 5.4, 'Sarah Natochenny', 'Michele Knotz', 'Bill Rogers', 'img/mewtwo.png'))
films.append(film ('BLAME !','Hiroyuki Seshita', 2017, 'anime', 106, 7, 'Sora Amamiya', 'Takahiro Sakurai', 'Kana Hanazawa', 'img/blame.jpg'))
films.append(film ('Porco Rosso','Hayao Miyazaki', 1995, 'anime', 89, 8.4, 'Michael Keaton', 'Cary Elwes', 'Jean Reno', 'img/porco_rosso.jpg'))


####### SPORT
films.append(film ('Rocky','John G. Avildsen', 1977, 'sport', 114, 8.1, 'Sylvester Stallone', 'Talia Shire', 'Burt Young', 'img/rocky.jpg'))
films.append(film ('Challengers','Luca Guadagnino', 2024, 'sport', 131, 7.9, 'Zendaya', 'Josh O Connor', 'Mike Faist', 'img/challengers.jpg'))
films.append(film ('Le mans 66',' James Mangold', 2019, 'sport', 153, 7.9, 'Matt Damon', 'Christian Bale', 'Caitriona Balfe', 'img/LE-MANS-66.jpg'))
films.append(film ('La méthode williams','Reinaldo Marcus Green', 2021, 'sport', 155, 7.9, 'Will Smith', 'Aunjanue Ellis-Taylor', 'Saniyya Sidney', 'img/williams.png'))
films.append(film ('The blind side','John Lee Hancock', 2010, 'sport', 129, 7.9, 'Sandra Bullock', 'Quinton Aaron', 'Tim McGraw', 'img/blind_side.jpg'))
films.append(film ('Amateur','Ryan Koo', 2018, 'sport', 96, 7.9, 'Michael Rainey Jr.', 'Josh Charles', 'Sharon Leal', 'img/Amateur.jpg'))
films.append(film ('Rez Ball','Sydney Freeland', 2024, 'sport', 113, 7.9, 'Jessica Matten', 'Julia Jones', 'Dallas Goldtooth', 'img/rez-ball.jpg'))
films.append(film ('Le haut du panier','Jeremiah Zagar', 2022, 'sport', 118, 7.9, 'Adam Sandler', 'Juancho Hernangomez', 'Queen Latifah', 'img/Le-haut-du-panier-affiche.jpg'))
films.append(film ('Space Jam','Malcolm D.Lee', 2021, 'sport', 115, 7.9, 'Lebron James', 'Don Cheadle', 'Khris Davis', 'img/space_jam.jpg'))
films.append(film ('Boxeur','Mitja Okorn', 2024, 'sport', 152, 7.9, 'Eryk Kulm', 'Adriana Chelbicka', 'Michal Pietrzak', 'img/boxeur.jpg'))


####### TIRES DE FAITS REELS
films.append(film ('La Liste De Schindler','Steven Spielberg', 1994, 'historique', 195, 9.2, 'Liam Neeson', 'Ben Kingsley', 'Ralph Fiennes', 'img/liste_de_s.jpg'))
films.append(film ('Oppenheimer','Christopher Nolan', 2023, 'historique', 181, 8.6, 'Cillian Murphy', 'Emily Blunt', 'Matt Damon', 'img/oppenheimer.jpg'))
films.append(film ('The Social Network','David Fincher', 2010, 'historique', 120, 8, 'Jesse Eisenberg', 'Justin Timberlake', 'Andrew Garfield', 'img/social_network.jpg'))
films.append(film ('Une Vie','James Hawes', 2024, 'historique', 109, 8.4, 'Anthony Hopkins', 'Johnny Flynn', 'Helena Bonham Carter', 'img/une_vie.jpg'))
films.append(film ('Le Roi','David Michôd', 2020, 'historique', 140, 6.6, 'Timothée Chalamet', 'Robert Pattinson', 'Ben Mendelsohn', 'img/le-roi.jpg'))
films.append(film ('The Fall Of The Roman Empire',' Anthony Mann', 1964, 'historique', 188, 7, ' Sophia Loren', 'Stephen Boyd', 'Alec Guinness', 'img/fall_roman_empire.jpg'))
films.append(film ('Einstein Et La Bombe','Anthony Philipson', 2024, 'historique', 76, 6.2, 'Albert Einstein', 'Aidan McArdle', 'Andrew Havill', 'img/einstein.jpg'))
films.append(film ('Outlaw King','David Mackenzie', 2020, 'historique', 121, 7.4, 'Chris Pine', 'Florence Pugh', 'Aaron Taylor-Johnson', 'img/outlaw_king.jpg'))
films.append(film ('La Bataille de l’Escaut','Matthijs van Heijningen Jr.', 2021, 'historique', 124, 7.4, 'Gijs Blom', 'Jamie Flatters', 'Susan Radder', 'img/la_bataille_de_l_escaut.jpg'))
films.append(film ('Arrete Moi si tu peux','Steven Spielberg', 2013, 'historique', 141, 8.4, 'Leonardo DiCaprio', 'Tom Hanks', 'Christopher Walken', 'img/arrete_moi.jpg'))

def process_films(films):
    names = []
    realisateurs = []
    annees = []
    genres = []
    durees = []
    notes = []
    actors = []
    imgs = []
    prices = []

    for i in range(len(films)):
        names.append(films[i].name)
        realisateurs.append(films[i].director)
        annees.append(films[i].year)
        durees.append(films[i].time)
        notes.append(films[i].rating)
        actors.append(films[i].actors)
        imgs.append(films[i].img)
        prices.append(films[i].price)
        if films[i].genre not in genres:          
            genres.append(films[i].genre)
    
    return names, realisateurs, annees, genres, durees, notes, actors, films, imgs, prices

names, realisateurs, annees, genres, durees, notes, actors, films, imgs, prices = process_films(films)
print(names)
