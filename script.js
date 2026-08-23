let reminders = [];

let alarmRunning = false;

let currentReminderIndex = null;

let score = 0;


// Add reminder
function addReminder() {

    const time = document.getElementById("timeInput").value;
    const work = document.getElementById("workInput").value.trim();
    const question = document.getElementById("questionInput").value.trim();
    const answer = document.getElementById("answerInput").value.trim();

    if (!time || !work || !question || !answer) {

        alert("Anni boxes fill cheyyi!");

        return;
    }


    reminders.push({

        time: time,

        work: work,

        question: question,

        answer: answer,

        done: false

    });


    document.getElementById("timeInput").value = "";

    document.getElementById("workInput").value = "";

    document.getElementById("questionInput").value = "";

    document.getElementById("answerInput").value = "";


    updateList();

    alert("Reminder add ayindi! ✅");
}


// Update reminder list
function updateList() {

    const list = document.getElementById("reminderList");

    list.innerHTML = "";


    if (reminders.length === 0) {

        list.innerHTML =
            '<p class="empty">No reminders added yet.</p>';

        return;
    }


    reminders.forEach((reminder, index) => {

        const div = document.createElement("div");

        div.className = "reminder";


        if (reminder.done) {

            div.classList.add("completed");

        }


        div.innerHTML = `

            ${reminder.done ? "✅" : "⏰"}

            <strong>${reminder.time}</strong>

            - ${reminder.work}

        `;


        list.appendChild(div);

    });
}


// Check time every second
setInterval(function () {

    const now = new Date();


    const hours =
        String(now.getHours()).padStart(2, "0");

    const minutes =
        String(now.getMinutes()).padStart(2, "0");


    const currentTime = `${hours}:${minutes}`;


    reminders.forEach((reminder, index) => {

        if (
            reminder.time === currentTime &&
            reminder.done === false &&
            reminder.triggered !== true
        ) {

            reminder.triggered = true;

            startAlarm(index);

        }

    });

}, 1000);


// Start alarm
function startAlarm(index) {

    currentReminderIndex = index;

    alarmRunning = true;


    const reminder = reminders[index];


    document.getElementById("popupWork").innerText =
        "Pani: " + reminder.work;


    document.getElementById("popupQuestion").innerText =
        "Question: " + reminder.question;


    document.getElementById("quizAnswer").value = "";

    document.getElementById("result").innerText = "";


    document.getElementById("quizPopup").style.display =
        "flex";


    speakAlarm(reminder.work);

}


// Voice alarm
function speakAlarm(work) {

    if (!alarmRunning) {
        return;
    }


    const message =
        new SpeechSynthesisUtterance(
            "Alarm! Your important work is " + work
        );


    message.onend = function () {

        if (alarmRunning) {

            setTimeout(function () {

                speakAlarm(work);

            }, 1000);

        }

    };


    window.speechSynthesis.cancel();

    window.speechSynthesis.speak(message);

}


// Check answer
function checkAnswer() {

    if (currentReminderIndex === null) {

        return;
    }


    const reminder =
        reminders[currentReminderIndex];


    const userAnswer =
        document
            .getElementById("quizAnswer")
            .value
            .trim()
            .toLowerCase();


    const correctAnswer =
        reminder.answer
            .trim()
            .toLowerCase();


    const result =
        document.getElementById("result");


    if (userAnswer === correctAnswer) {

        // Stop alarm
        alarmRunning = false;

        window.speechSynthesis.cancel();


        reminder.done = true;


        score++;

        document.getElementById("score").innerText =
            score;


        result.innerText =
            "Correct Answer! 🎉 Alarm stopped 🔕";


        updateList();


        setTimeout(function () {

            document.getElementById("quizPopup").style.display =
                "none";

        }, 1000);


        currentReminderIndex = null;

    }

    else {

        result.innerText =
            "Wrong answer! Try Again 🔔";

        speakAlarm(reminder.work);

    }

}
