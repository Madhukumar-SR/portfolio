package com.madhu.people;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;
import java.util.*;
import java.time.LocalDate;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
@SpringBootApplication
@RestController
public class Application {
  private final JdbcTemplate jdbc;
  public Application(JdbcTemplate jdbc){this.jdbc=jdbc;}
  public static void main(String[] args){SpringApplication.run(Application.class,args);}
  record Employee(String name,String department,String email){}
  record Attendance(long employeeId,String day,String status){}
  record Leave(long employeeId,String startDay,String endDay,String reason){}
  record Decision(String status){}
  void auth(String key){String expected=System.getenv("EMPLOYEE_API_KEY");if(expected==null||expected.isBlank())throw new ResponseStatusException(HttpStatus.FORBIDDEN,"Read-only demo");if(key==null||!MessageDigest.isEqual(expected.getBytes(StandardCharsets.UTF_8),key.getBytes(StandardCharsets.UTF_8)))throw new ResponseStatusException(HttpStatus.UNAUTHORIZED);}
  void valid(boolean ok){if(!ok)throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Invalid input");}
  boolean str(String s,int max){return s!=null&&!s.isBlank()&&s.length()<=max;}
  LocalDate date(String s){try{return LocalDate.parse(s);}catch(Exception e){throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Invalid date");}}
  void exists(int rows){if(rows==0)throw new ResponseStatusException(HttpStatus.NOT_FOUND);}
  void employeeExists(long id){exists(jdbc.queryForObject("SELECT COUNT(*) FROM employees WHERE id=?",Integer.class,id));}
  void check(Employee e){valid(e!=null&&str(e.name,100)&&str(e.department,80)&&str(e.email,150)&&e.email.contains("@"));}
  @GetMapping("/health") Map<String,String> health(){return Map.of("status","ok");}
  @GetMapping("/api/employees") List<Map<String,Object>> employees(){return jdbc.queryForList("SELECT * FROM employees ORDER BY id DESC LIMIT 500");}
  @PostMapping("/api/employees") @ResponseStatus(HttpStatus.CREATED) void add(@RequestHeader(value="X-API-Key",required=false)String key,@RequestBody Employee e){auth(key);check(e);jdbc.update("INSERT INTO employees(name,department,email) VALUES(?,?,?)",e.name,e.department,e.email);}
  @PutMapping("/api/employees/{id}") void edit(@RequestHeader(value="X-API-Key",required=false)String key,@PathVariable long id,@RequestBody Employee e){auth(key);check(e);exists(jdbc.update("UPDATE employees SET name=?,department=?,email=? WHERE id=?",e.name,e.department,e.email,id));}
  @DeleteMapping("/api/employees/{id}") void remove(@RequestHeader(value="X-API-Key",required=false)String key,@PathVariable long id){auth(key);exists(jdbc.update("DELETE FROM employees WHERE id=?",id));}
  @GetMapping("/api/attendance") List<Map<String,Object>> attendance(){return jdbc.queryForList("SELECT * FROM attendance ORDER BY day DESC LIMIT 500");}
  @PostMapping("/api/attendance") @ResponseStatus(HttpStatus.CREATED) void attendance(@RequestHeader(value="X-API-Key",required=false)String key,@RequestBody Attendance a){auth(key);valid(a!=null&&a.status!=null&&Set.of("present","absent","remote").contains(a.status));employeeExists(a.employeeId);try{jdbc.update("INSERT INTO attendance(employee_id,day,status) VALUES(?,?,?)",a.employeeId,date(a.day),a.status);}catch(org.springframework.dao.DuplicateKeyException e){throw new ResponseStatusException(HttpStatus.CONFLICT,"Attendance already recorded");}}
  @GetMapping("/api/leaves") List<Map<String,Object>> leaves(){return jdbc.queryForList("SELECT * FROM leave_requests ORDER BY id DESC LIMIT 500");}
  @PostMapping("/api/leaves") @ResponseStatus(HttpStatus.CREATED) void leave(@RequestHeader(value="X-API-Key",required=false)String key,@RequestBody Leave l){auth(key);valid(l!=null&&str(l.reason,200));employeeExists(l.employeeId);LocalDate start=date(l.startDay),end=date(l.endDay);valid(!end.isBefore(start));jdbc.update("INSERT INTO leave_requests(employee_id,start_day,end_day,reason,status) VALUES(?,?,?,?,?)",l.employeeId,start,end,l.reason,"pending");}
  @PutMapping("/api/leaves/{id}") void decision(@RequestHeader(value="X-API-Key",required=false)String key,@PathVariable long id,@RequestBody Decision d){auth(key);valid(d!=null&&d.status!=null&&Set.of("approved","rejected").contains(d.status));exists(jdbc.update("UPDATE leave_requests SET status=? WHERE id=? AND status='pending'",d.status,id));}
}
