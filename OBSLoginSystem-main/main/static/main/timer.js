function startTimer(target, id) {
    const targetDate = new Date(target).getTime()
    let x

    function updateTimer() {
        const now = new Date().getTime()
        const diff = targetDate - now
        
        if (diff < 0) {
            clearInterval(x);
            document.getElementById(id).innerHTML = "SONLANDI"
        } else {
            const minutes = Math.floor((diff % (1_000 * 60 * 60)) / (1_000 * 60))
            const seconds = Math.floor((diff % (1_000 * 60)) / 1_000)
            document.getElementById(id).innerHTML = `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`
        }
    }
    
    x = setInterval(updateTimer, 1_000)
    updateTimer()

    console.log("Timer started for ", id)
}