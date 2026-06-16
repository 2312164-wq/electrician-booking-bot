import { useState } from "react";
import API from "../services/api";
import "./ChatPage.css";


export default function ChatPage(){


const [message,setMessage] = useState("");


const [messages,setMessages] = useState([

{
sender:"bot",
text:"👋 Welcome! How can I help you today?"
}

]);


const [showDate,setShowDate] = useState(false);

const [showTime,setShowTime] = useState(false);





const sendMessage = async(customMessage=null)=>{


const userMessage =
customMessage || message;



if(!userMessage.trim())
return;




setMessages(prev=>[

...prev,

{
sender:"user",
text:userMessage
}

]);



setMessage("");




try{


const response = await API.post(

"/chat",

{

session_id:"user123",

message:userMessage,

history:[]

}

);



const botReply =
response.data.reply;



setMessages(prev=>[

...prev,

{

sender:"bot",

text:botReply

}

]);





// SHOW DATE PICKER

if(
botReply.includes(
"preferred date"
)
){

setShowDate(true);

}




// SHOW TIME PICKER

if(
botReply.includes(
"preferred time"
)
){

setShowTime(true);

}



}



catch(error){


console.log(error);



setMessages(prev=>[

...prev,

{

sender:"bot",

text:"❌ Backend connection failed"

}

]);


}



};







return(

<div className="page">



<div className="chat-container">



<div className="header">


⚡ Electrician Booking Assistant


<div className="online">

🟢 Online

</div>


</div>






<div className="chat-box">


{
messages.map((msg,index)=>(


<div

key={index}

className={

msg.sender==="user"

?

"message user"

:

"message bot"

}

>


{msg.text}


</div>


))

}



{/* DATE PICKER */}



{

showDate &&


<div className="booking-card">


<h3>
📅 Select Date
</h3>


<input


type="date"



onChange={(e)=>{


sendMessage(
e.target.value
);


setShowDate(false);

setShowTime(true);


}}


/>



</div>



}





{/* TIME PICKER */}



{

showTime &&


<div className="booking-card">


<h3>
⏰ Select Time
</h3>



<select



onChange={(e)=>{


sendMessage(
e.target.value
);



setShowTime(false);


}}



>


<option>
Choose Time
</option>


<option>
09:00 AM
</option>


<option>
12:00 PM
</option>


<option>
03:00 PM
</option>


<option>
06:00 PM
</option>


<option>
08:00 PM
</option>



</select>



</div>


}






</div>






<div className="input-area">


<input


value={message}



placeholder="Type message..."



onChange={(e)=>
setMessage(e.target.value)
}




onKeyDown={(e)=>{


if(e.key==="Enter")

sendMessage();


}}


/>




<button

onClick={()=>
sendMessage()
}

>

Send

</button>




</div>





</div>


</div>


)


}