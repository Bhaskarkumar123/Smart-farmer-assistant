class ResponseEngine:

    def generate(self, intent, data, language):

        if data is None:

            if language == "hindi":

                return "माफ़ कीजिए, मुझे इस विषय की जानकारी नहीं मिली।"

            elif language == "hinglish":

                return "Sorry, mujhe is topic ki information nahi mili."

            else:

                return "Sorry, I couldn't find information about this."

        # =====================================
        # Crop Response
        # =====================================

        if intent == "crop":

            if language == "english":

                return f"""
                 Crop Information

            Season : {data['season']}

            Soil : {data['soil']}

            Temperature : {data['temperature']}

            Water : {data['water']}

            Tips:

             {data['tips'][0]}
             {data['tips'][1]}
             {data['tips'][2]}
            """

            elif language == "hinglish":

              return f"""
                Crop Information

            Season : {data['season']}

            Best Soil : {data['soil']}

            Temperature : {data['temperature']}

            Water Need : {data['water']}

            Tips:

             {data['tips'][0]}
             {data['tips'][1]}
             {data['tips'][2]}
            """

            else:

                 return f"""
              फसल की जानकारी

            सीजन : {data['season']}

            मिट्टी : {data['soil']}

            तापमान : {data['temperature']}

            पानी : {data['water']}

            सलाह:

              {data['tips'][0]}
              {data['tips'][1]}
              {data['tips'][2]}
            """

        # =====================================
        # Disease Response
        # =====================================

        if intent == "disease":

            return f"""
        Disease Information

        Symptoms :

        {data['symptoms']}

        Cause :

        {data['cause']}

        Treatment :

        {data['treatment']}

        Prevention :

        {data['prevention']}
        """

        # =====================================
        # Fertilizer
        # =====================================

        if intent == "fertilizer":

            return f"""
        Fertilizer Recommendation

        Fertilizer :

        {data['fertilizer']}

        Recommended Dose :

        {data['dose']}
        """

        # =====================================
        # Scheme
        # =====================================

        if intent == "scheme":

            return f"""
        Government Scheme

        Benefit :

        {data['benefit']}

        Official Website :

        {data['website']}
        """

        return "Information Found."