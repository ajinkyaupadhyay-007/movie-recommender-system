import streamlit as st
import pickle as pkl
import pandas as pd
similarity=pkl.load(open('sim.pkl','rb'))
def fetch_poster(movie_id):
    response=requests.get()
def recommend(movie):
    movies_index=movies[movies['title']==movie].index[0]
    distances=similarity[movies_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies
movies_list=pkl.load(open('movies_dict.pkl','rb'))
movies=pd.DataFrame(movies_list)
st.title('Movie Recommender System')
selected_movie=st.selectbox('select a movie',movies['title'].values)
if st.button('recommend'):
    recommendations=recommend(selected_movie)
    for i in recommendations:
        st.write(i)