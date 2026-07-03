const ctx = document.getElementById("protocolChart");

new Chart(ctx, {

    type: "pie",

    data: {

        labels: ["TCP", "UDP", "ICMP", "Other"],

        datasets: [{

            label: "Protocols",

            data: [

                protocolData.tcp,
                protocolData.udp,
                protocolData.icmp,
                protocolData.other

            ]

        }]

    },

    options: {

        responsive: true,

        plugins: {

            legend: {

                position: "bottom"

            }

        }

    }

});
