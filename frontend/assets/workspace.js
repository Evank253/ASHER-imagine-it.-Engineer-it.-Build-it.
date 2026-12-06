const $ = (s) => document.querySelector(s);\nconst projectFromUrl = new URLSearchParams(window.location.search).get("project");\nif (projectFromUrl && /^[a-f0-9]{32}$/.test(projectFromUrl)) $("#project-id").value = projectFromUrl;
async function request(path, options={}) {
  const response=await fetch(path,{headers:{"Content-Type":"application/json"},...options});
  const data=await response.json().catch(()=>({}));
  if(!response.ok) throw new Error(data.detail||"Request failed");
  return data;
}
$("#build-form").addEventListener("submit",async(event)=>{
  event.preventDefault();
  const id=$("#project-id").value.trim();
  const brief=$("#brief").value.trim();
  const button=$("#plan-button");
  button.disabled=true;button.textContent="Engineering…";
  $("#message").textContent="Running transparent baseline planning and preflight.";
  $("#output").textContent="Working…";
  try{
    const project=await request("/api/projects/"+id);
    const plan=await request("/api/projects/"+id+"/engineering-plan",{method:"POST",body:JSON.stringify({brief})});
    const screening=plan.security_screen;
    if(screening.status==="REVIEW_REQUIRED"){
      $("#message").textContent="Security preflight flagged this brief. Starter generation is blocked pending human review.";
      $("#output").textContent=JSON.stringify(plan,null,2);
      return;
    }
    const scaffold=await request("/api/projects/"+id+"/scaffold",{method:"POST",body:JSON.stringify({brief})});
    const verification=await request("/api/projects/"+id+"/verify",{method:"POST"});
    $("#message").textContent="Starter artifacts created. Structural verification: "+verification.status;
    $("#output").textContent=JSON.stringify({project:{id:project.id,name:project.name},engineering_plan:plan,scaffold,verification},null,2);
  }catch(error){$("#message").textContent=error.message;$("#output").textContent="No successful result returned.";}
  finally{button.disabled=false;button.textContent="Generate engineering plan →";}
});
