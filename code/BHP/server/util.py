import json 
import pickle #To read JSON files (columns.json) and load a saved ML model (.pickle file).
import numpy as np

__locations = None #it can have value in list 
__data_columns = None #it can have a value of everything excluding [3:] such as area, sqft
__model = None #trained ml model 

#The three __* variables are module-level globals used to cache artifacts after they are loaded. Initially they are None.


def get_location_names():
    return __locations #When called it returns the list of location names that was loaded into __locations.

def load_saved_artifacts(): #is the function that reads the saved files (artifacts).
    print("loading saved artifacts...start")
    global __data_columns #they are assign globally so they can updayte value in |up | moduls level globals
    global __locations #take the value of location and dat_coloumns globally 
    global __model 

    with open("/Users/anshpatel/Downloads/code/BHP/server/artifacts/columns.json", "r") as f: #It opens ./artifacts/columns.json and reads the data_columns list.
        __data_columns = json.load(f)['data_columns'] #take the value of coloums convert into dictionary , data_coloumns is a key stored value in list called data_columns, we will extract the data from key so , we can get the value from {"": []},to just value [] only list called data_cluons that include data_coloumns = ["room","sqft""loc1","loc2"] first 3 coloumns are not location that are useless, so in next line we will slice it [3:]
        __locations = __data_columns[3:] #takes all columns from index 3 onward and treats them as location names.

    with open("/Users/anshpatel/Downloads/code/BHP/server/artifacts/Realestate.pickle", "rb") as f:
        __model = pickle.load(f)
    print("loading saved artifacts...done") #Opens the pickled model file and loads it into __model.
#After this, __model holds your trained model object (e.g., a scikit-learn regressor) ready to be used for predictions.


def get_estimated_price(location, sqft, bhk, bath): #for price prediction 
    try:
        loc_index = __data_columns.index(location.lower())
    except:
        loc_index = -1

    x = np.zeros(len(__data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk

    if loc_index >= 0:
        x[loc_index] = 1

    return round(__model.predict([x])[0],2)





if __name__ == '__main__':
    load_saved_artifacts()
    print(get_location_names())
    print(get_estimated_price('1st block jayanagar',1200,3,3))
