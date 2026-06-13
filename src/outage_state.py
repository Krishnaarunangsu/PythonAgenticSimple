from abc import ABC, abstractmethod
from concurrent.futures import ThreadPoolExecutor
from typing import List, Tuple, Union, Dict, TypedDict
import json


#===========================================
# SHARED STATE
#===========================================
class OutageState(ABC):
    esn:str
    til_result: Dict
    osa_result: Dict
    recommendation_result: Dict
    approval_status:str



