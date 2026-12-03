from numpy import floor
import json
import pandas as pd
import os


media_dir = '/home/jlm/jlmalewicz.github.io/media/'


# File paths + config options
ALBUM_CSV_FILE_PATH = media_dir+'dat/album_list.csv'
ALBUM_JSON_FILE_PATH, save_albums_to_json = media_dir+'dat/album_list.json', True
ARTIST_JSON_FILE_PATH, save_artists_to_json = media_dir+'dat/artist_list.json', True


    

genre_master_catalog = {
    'rock':         ['punk', 'alternative-rock','classic-rock','post-rock','glam-rock','krautrock'],
    'dance':        ['disco', 'house', 'europop','jungle'],
    'ambient':      ['idm', 'drone', 'game-soundtrack'],
    'electronic':   ['electronic','chiptune','space-pop'],
    'jazz' :        ['funk','cool-jazz','bebop','soul'],
    'pop' :         ['art-pop','baroque-pop',],
    'folk':         ['country', 'chamber-folk','ballad'],
    'experimental': ['avant-guarde', 'avant-guarde jazz'],
    'orchestral':   ['classical',]
                        }
genre_master_list = []


def parse_artist_to_sorted(artist_name):
    '''
    sorts individual artist string into 'Lastname, Firstname' format when applicable
    '''

    if not isinstance(artist_name, str) or not artist_name.strip():
        return artist_name

    
    artist = artist_name.replace('’',"'").strip()
    _first   = ""
    _main    = ""
    _article = ""
    _and_x   = ""

    words = artist.split(" ")

    # -1-  Check for leading article
        # if 1st word of ARTIST is an article, remove for sorting
    if words[0].lower() in ['les', 'the','la','le']:
        _main    = artist.split(' ',1)[1]
        _article = words[0]
        return f"{_main}, {_article}"


    # -2-  Check for single-word or exceptions
        # if ARTIST == 1word, easy sort
    exceptions = [
                    'Blonde Redhead', 'Cat Power', 'FKA Twigs', 'Grizzly Bear','Jefferson Airplane', 
                    'Joy Division', 'Led Zeppelin', 'Massive Attack','Pink Floyd','Sigur Rós','Sun Kil Moon',
                    'Talking Heads', 'Tame Impala', 'Violent Femmes', 'Weyes Blood', 'Godspeed You Black Emperor!',
                    'Fatboy Slim', 'King Crimson', 'Aphex Twin', 'U.S. Girls', 'Panda Bear'
                 ]
    
    if len(words) == 1 or artist in exceptions:
        return artist


    # -3-  Check if multi-artist/collab name

    for _and_ in [" and ", " et ", " & "]:
        if _and_ in artist.lower():
            _and_x = _and_+artist.split(_and_,1)[1]
            artist = artist.split(_and_)[0].strip()
            words = artist.split(" ")
            break

        # if artist[0] == ' ':
        #     artist = artist[1:]
        # elif artist[-1] == ' ':
        #     artist = artist[:-1]


    if len(words) == 1:
        _main  = artist
        _first = "" 


    if len(words) == 2:
        if words[0].lower() in ['st.', 'st', 'saint']:
            _main = artist
            _first = ""
        else:
            _main  = words[1]
            _first = words[0]


    elif len(artist.split(' ')) == 3:
        if words[1].lower() in ['de']:
            _main  = artist.split(' ',1)[1]
            _first = words[0]
        elif words[-1].lower() in ['band','group','jr.','junior','jr','senior']:
            _first = words[0]
            _main  = words[1]
            _and_x = f" ({words[-1]})" + _and_x
        
        else:
            _main  = words[-1]
            _first = " ".join(words[:2]) #words[0]+' '+artist.split(' ')[1]

    if _first:
        return f"{_main}, {_first}{_and_x}".strip()
    return f"{_main}{_and_x}".strip()



def parse_album_properties(row):
    '''
    calculates decade, image and formats genre for a single row
    '''
    artist = str(row['Artist']).replace('’',"'").strip()
    album  = str(row['Album']).replace('’',"'").strip()
    album_plain = album.replace(':','').replace('/','')#.replace('.','').replace('!','')

    if pd.notna(row.get("Year")) and str(row["Year"]).isdigit():
        row['Decade'] = int(10 * floor(float(row['Year']) / 10))
    else:
        row['Decade'] = None


    row['Year'] = str(int(row['Year']))
    row['Image'] = f"img/cds/{artist} - {album_plain}.jpg"
    # row['Image'] = f"img/cds/"+row['Image']


    # process, format, collect genres:
    if pd.notna(row.get("Genre")) and str(row["Genre"]).strip():
        genres = [item.strip().lower() for item in str(row['Genre']).split('/')]
        row['Genre'] = " / ".join(genres)

        for g in genres:
            if g not in genre_master_list:
                genre_master_list.append(g)
        # row['Parent Genre'] -----> that's the one used for classifying
    return row



# # # 
# 1 # READ AND PROCESS ALBUM CSV TO JSON
# # # 

# read
df_album = pd.read_csv(ALBUM_CSV_FILE_PATH)
# generate artist, sorted column in bulk
df_album["Artist, sorted"] = df_album["Artist"].apply(parse_artist_to_sorted)
# process other properties row-by-row
df_album = df_album.apply(parse_album_properties, axis=1)
# sort by Artist, then Year
df_album = df_album.sort_values(
    by=["Artist, sorted","Year"], ascending=[True,True]
)

# export to JSON
if save_albums_to_json:
    album_dict = df_album.to_dict(orient='records')
    with open(ALBUM_JSON_FILE_PATH, mode='w', encoding='utf-8') as f:
        json.dump(album_dict, f, indent=4, ensure_ascii=False)
    print(
        f"Successfully converted {ALBUM_CSV_FILE_PATH} to {ALBUM_JSON_FILE_PATH} :)"
    )

# # # 
# 2 # READ, SYNC AND UPDATE ARTIST JSON
# # # 

if os.path.exists(ARTIST_JSON_FILE_PATH):
    with open(ARTIST_JSON_FILE_PATH, mode='r', encoding='utf-8') as f:
        try:
            artist_data = json.load(f)
        except json.JSONDecodeError:
            artist_data = []
else:
    artist_data = []

artist_lookup = {item["Artist"]: item for item in artist_data}
for artist_name, group in df_album.groupby('Artist'):
    album_list = []
    for _, row in group.iterrows():
        year_str = (
            f" ({int(row['Year'])})"
            if pd.notna(row['Year']) and str(row["Year"]).isdigit()
            else ""
        )
        album_list.append(f"{row['Album']}{year_str}")

    if artist_name in artist_lookup:
        artist_lookup[artist_name]["Albums"] = album_list
    else:
        sorted_name = group["Artist, sorted"].iloc[0]
        new_artist_entry = {
            "Artist": artist_name,
            "Artist, sorted": sorted_name,
            "Albums": album_list,
            "Bio": '',
            "Image":  f"img/artists/{artist_name}.jpg"
        }
        artist_data.append(new_artist_entry)
        artist_lookup[artist_name] = new_artist_entry

artist_data.sort(key=lambda x: x.get("Artist, sorted", x['Artist']))

if save_artists_to_json:
    with open(ARTIST_JSON_FILE_PATH, mode='w', encoding='utf-8') as f:
        json.dump(artist_data, f, indent=4, ensure_ascii=False)
    print(
        f"Successfully updated and saved artist catalog to {ARTIST_JSON_FILE_PATH}"
    )

print('\nDiscovered Genres:', sorted(genre_master_list))

# with open(ALBUM_CSV_FILE_PATH, mode='r', encoding='utf-8-sig') as f:
#     alb_reader = csv.DictReader(f)
#     alb_rows = list(alb_reader)

# with open(ARTIST_CSV_FILE_PATH, mode='r', encoding='utf-8-sig') as g:
#     art_reader = csv.DictReader(g)
#     art_rows = list(art_reader)
    
    # print('.csv file opened..............')


# for art in artist

# for entry in df_album:
    ##### if cd['Author'] in ['Simone de Beauvoir', 'Simone De Beauvoir']:
    #####     lastname='debeauvoir'
    ##### elif len(cd['Author'].split(',')) > 1:
    #####     lastname = unidecode(cd['Author'].split(',')[0].split(' ')[-1].lower())
    ##### else:
    #####     lastname = unidecode(cd['Author'].split(' ')[-1].lower())
####
    ##### cd['last name'] = lastname
####
    ##### title = unidecode(cd['Title']).lower()
    ##### title = title.split(':')[0]
    ##### title = title.split('/')[0]
    ##### title = title.replace(' ','').replace(',','').replace('!','').replace('?','').replace("'","").replace('’','').replace('.','').replace('-','').replace('&','and').replace('#','')
