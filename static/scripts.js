// Just an example - currently prints projects to console
fetch("/api/projects")
  .then(res => res.json())
  .then(data => console.log("Projects loaded:", data));

fetch("/api/certificates")
  .then(res => res.json())
  .then(data => console.log("Certificates loaded:", data));
