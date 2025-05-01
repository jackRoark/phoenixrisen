const accountSid = 'AC35440b63fc00bc0420c37c02593580aa';
const authToken = 'a7daa10ee9d11f33a88d5a7149bd04fa';
const client = require('twilio')(accountSid, authToken);
client.messages
    .create({
        to: '4808186691'
    })
    .then(message => console.log(message.sid));



curl 'https://api.twilio.com/2010-04-01/Accounts/AC35440b63fc00bc0420c37c02593580aa/Messages.json' -X POST -u AC35440b63fc00bc0420c37c02593580aa:818aeab8c7707346448f6d6c02e6b12a





