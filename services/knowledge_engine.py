import json

class KnowledgeEngine:

    def __init__(self):

        with open("knowledge/crop_data.json","r") as f:
            self.crop=json.load(f)

        with open("knowledge/disease_data.json","r") as f:
            self.disease=json.load(f)

        with open("knowledge/fertilizer_data.json","r") as f:
            self.fertilizer=json.load(f)

        with open("knowledge/scheme_data.json","r") as f:
            self.scheme=json.load(f)

    def search(self,intent,text):

        text=text.lower()

        if intent=="crop":

            for crop in self.crop:

                if crop in text:

                    return self.crop[crop]

            if len(self.crop) > 0:
             first_crop = list(self.crop.keys())[0]
             return self.crop[first_crop]

        if intent=="disease":

            for disease in self.disease:

                if disease in text:

                    return self.disease[disease]
            if len(self.disease) > 0:
                first = list(self.disease.keys())[0]
                return self.disease[first]    

        if intent=="fertilizer":

            for crop in self.fertilizer:

                if crop in text:

                    return self.fertilizer[crop]

            if len(self.fertilizer) > 0:
                first = list(self.fertilizer.keys())[0]
                return self.fertilizer[first]   

        if intent=="scheme":

            for scheme in self.scheme:

                if scheme in text:

                    return self.scheme[scheme]
            if len(self.scheme) > 0:
                first = list(self.scheme.keys())[0]
                return self.scheme[first]    

        return None