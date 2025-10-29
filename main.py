import streamlit as st
import json
import uuid
import shutil
import os
import time, glob

from urllib.parse import urlparse, parse_qs
import requests
import jwt
from jwt import PyJWTError


st.set_page_config(page_title="Maintenance", page_icon="🚧")

    
st.markdown("---")
st.markdown("<h1 style='text-align: center;'>🚧 MAINTENANCE INFO</h1>", unsafe_allow_html=True)
st.markdown("---")

col1, col2, col3 = st.columns(3)
col1.page_link("https://enginapps.it", label="www.enginapps.it", icon="🏠")
#st.write("Application Start")

st.markdown("## Sorry. The Application is in maintenance in order to correct some malfunctions ... ##" )
#st.markdown("## It will be back soon. ##" )
st.markdown("Please try again later ...   ")



