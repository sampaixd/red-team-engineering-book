provider "aws" {
    region = "eu-north-1"
}

data "aws_ami" "ubuntu" {
    most_recent = "true"
    owners = ["aws-marketplace"]

    
  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }

    filter {
        name = "virtualization-type"
        values = ["hvm"]
    }
}

variable "access_addr" {
    type = string
    default = "0.0.0.0/0"
}

resource "aws_security_group" "vpn_group" {
    name = "vpn_group"
    description = "Allow ports for VPN and SSH access"

    # vpn access
    ingress {
        from_port = 1194
        to_port = 1194
        protocol = "udp"
        cidr_blocks = ["0.0.0.0/0"]
    }

    # ssh access
    ingress {
        from_port = 22
        to_port = 22
        protocol = "tcp"
        cidr_blocks = [var.access_addr]
    }

    egress {
        from_port = 0
        to_port = 0
        protocol = "-1"
        cidr_blocks = ["0.0.0.0/0"]
    }
}

resource "aws_instance" "primary_vpn" {
    ami = data.aws_ami.ubuntu.id
    instance_type = "t3.micro"
    security_groups = [aws_security_group.vpn_group.name]
    key_name = "primary-c2-key"

    tags = {
        Name = "Primary vpn"
    }
}

output "IP" {
    value = aws_instance.primary_vpn.public_ip
}