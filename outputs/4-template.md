# 4-template

_Model: qwen2.5:3b (local, via Ollama), temperature 0.3_

## Turn 1: prompt

```text
You are an experienced <SUBJECT> teacher.
<instructions>Write a <DURATION>-minute lesson plan with headings: Objectives, Standards, Materials, Hook, Direct Instruction, Activity, Assessment, Exit Ticket. Give each section a time box that adds up to <DURATION>.</instructions>
<context><GRADE>, <CLASS_CONTEXT></context>
<topic><TOPIC></topic>
<standard><STANDARD></standard>

Filled in:
SUBJECT=computer science, DURATION=50, GRADE=Grade 11, CLASS_CONTEXT=12 students, one laptop each, TOPIC=How a VPC isolates resources (subnets, route tables, security groups), STANDARD=CSTA 3A-NI-06: recommend security measures to address threats.
```

## Turn 1: response (62s)

### Lesson Plan: Subnets, Route Tables, and Security Groups

#### Context
**SUBJECT:** Computer Science  
**GRADE:** Grade 11  
**CLASS CONTEXT:** 12 students  
**TOPIC:** Subnets, Route Tables, and Security Groups  
**STANDARD:** CSTA 3A-NI-06: recommend security measures to address threats.

---

### Objectives

- Students will be able to explain the purpose and function of subnets, route tables, and security groups in a network.
- Students will be able to identify and describe the security measures that can be implemented using these features.
- Students will be able to create a basic route table and security group configuration for a network.

### Time Boxed Lesson Plan (50 minutes)

#### 0-2 minutes: Hook
**Hook:**  
- Begin the lesson with a brief discussion on the importance of network security. Ask students if they have ever heard of a network breach or security incident. What measures do they think are necessary to secure a network?  
- Introduce the topic by asking students if they have heard of subnets, route tables, and security groups. Explain that today, they will learn about these concepts and how they contribute to the security and functionality of a network.

#### 3-5 minutes: Direct Instruction
**Direct Instruction:**  
- Explain the concept of subnets, route tables, and security groups.  
- Subnets: A subnet is a segment of an IP address that is used to divide a network into smaller, more manageable segments.  
- Route Tables: A route table is a collection of routing rules that determine how data packets are forwarded to their destination.  
- Security Groups: Security groups are used to control network traffic between virtual machines and network interfaces. They are a form of firewall that allows or denies traffic based on predefined rules.

**Time Box:** 3 minutes

#### 6-10 minutes: Activity
**Activity:**  
- Divide students into small groups of 3-4.  
- Provide each group with a simple network diagram and a set of instructions to create a route table and security group configuration.  
- Students will use a network simulator tool (e.g., Packet Tracer, Cisco Packet Tracer) to create their network and configure the route table and security group.  
- Circulate the room to assist groups as needed.

**Time Box:** 5 minutes

#### 11-15 minutes: Assessment
**Assessment:**  
- Have each group present their network configuration to the class.  
- Students should be able to explain the purpose and function of their route table and security group configurations.  
- Ask students to identify potential security vulnerabilities in their network and suggest improvements to their configurations.

**Time Box:** 4 minutes

#### 16-20 minutes: Exit Ticket
**Exit Ticket:**  
- Students will complete a short exit ticket where they will:
  - Explain the concept of a subnet and how it is used in a network.
  - Describe the purpose of a route table and how it contributes to network functionality.
  - Identify a potential security threat and suggest a security measure to address it using a security group.

**Time Box:** 4 minutes

#### 21-25 minutes: Wrap-Up
**Wrap-Up:**  
- Conclude the lesson by summarizing the key points covered: subnets, route tables, and security groups.
