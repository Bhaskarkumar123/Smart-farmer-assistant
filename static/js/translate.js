const dictionary={

en:{
title:"AI Plant Disease Detection",
upload:"Upload Leaf Image",
treatment:"Treatment",
prevention:"Prevention"
},

hi:{
title:"एआई पौधा रोग पहचान",
upload:"पत्ती अपलोड करें",
treatment:"उपचार",
prevention:"बचाव"
}

};

document.getElementById("language").addEventListener("change",function(){

let lang=this.value;

document.getElementById("title").innerHTML=
dictionary[lang].title;

});