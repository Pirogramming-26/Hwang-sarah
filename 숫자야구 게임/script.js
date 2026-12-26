let attempts=9;
let answer=[];

const inputs=[
    document.getElementById('number1'),
    document.getElementById('number2'),
    document.getElementById('number3'),
];
const attemptsEl=document.getElementById('attempts');
const resultsEl=document.getElementById('results');
const resultImg=document.getElementById('game-result-img');
const submitBtn=document.querySelector('.submit-button');

function makeAnswer() {
    const nums = [];
    while (nums.length<3) {
        const n = Math.floor(Math.random()*10);
        if (!nums.includes(n)) {
            nums.push(n);
        }
    }
    return nums;
}

function clearInputs() {
    inputs.forEach((input)=> {
        input.value='';
    });
    inputs[0].focus();
}

function initGame() {
    attempts = 9;
    answer = makeAnswer();
    attemptsEl.textContent = attempts;
    resultsEl.innerHTML='';
    resultImg.style.display='none';
    resultImg.src='';
    submitBtn.disabled=false;
    clearInputs();
}

function check_numbers() {
    const values=inputs.map((input)=> input.value);

    if(values.some((v)=> v==='')) {
        clearInputs();
        return;
    }
    const guess = values.map(Number);

    let strike=0;
    let ball=0;
    guess.forEach((num,i)=>{
        if (num===answer[i]) {
            strike++;
        } else if (answer.includes(num)) {
            ball++;
        }
    });

    attempts--;
    attemptsEl.textContent=attempts;

    const row=document.createElement('div');
    row.classList.add('check-result');

    const left = document.createElement('div');
    left.classList.add('left');
    left.textContent = guess.join(' ');

    const right = document.createElement('div');
    right.classList.add('right');
    if (strike===0 && ball===0) {
        right.innerHTML= '<span class = "num-result out">O</span>';
    } else {
        right.innerHTML=
        `${strike} <span class="num-result strike">S</span> `+
        `${ball} <span class="num-result ball">B</span>`;
    }

    row.appendChild(left);
    row.append(':');
    row.appendChild(right);
    resultsEl.appendChild(row);

    if (strike===3) {
        resultImg.src = 'success.png';
        resultImg.style.display='block';
        sumnitBtn.disabled=true;
    } else if (attempts === 0){
        resultImg.src='fail.png';
        resultImg.style.display='block';
        submitBtn.disabled=true;
    }
    clearInputs();
}

initGame();