
@description('Azure region for the network resources')
param location string = resourceGroup().location

@description('Virtual network name')
param virtualNetworkName string = 'secureapi-vnet'

@description('Application Gateway subnet CIDR')
param gatewaySubnetPrefix string = '10.10.1.0/24'

@description('Application subnet CIDR')
param applicationSubnetPrefix string = '10.10.2.0/24'

@description('Application port')
param applicationPort int = 8000

resource applicationNsg 'Microsoft.Network/networkSecurityGroups@2024-05-01' = {
  name: 'secureapi-app-nsg'
  location: location
  properties: {
    securityRules: [
      {
        name: 'Allow-HTTPS-From-Gateway'
        properties: {
          priority: 100
          direction: 'Inbound'
          access: 'Allow'
          protocol: 'Tcp'
          sourceAddressPrefix: gatewaySubnetPrefix
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: string(applicationPort)
        }
      }
      {
        name: 'Deny-Other-Inbound'
        properties: {
          priority: 4096
          direction: 'Inbound'
          access: 'Deny'
          protocol: '*'
          sourceAddressPrefix: '*'
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: '*'
        }
      }
    ]
  }
}

resource virtualNetwork 'Microsoft.Network/virtualNetworks@2024-05-01' = {
  name: virtualNetworkName
  location: location
  properties: {
    addressSpace: {
      addressPrefixes: [
        '10.10.0.0/16'
      ]
    }
    subnets: [
      {
        name: 'ApplicationGatewaySubnet'
        properties: {
          addressPrefix: gatewaySubnetPrefix
        }
      }
      {
        name: 'ApplicationSubnet'
        properties: {
          addressPrefix: applicationSubnetPrefix
          networkSecurityGroup: {
            id: applicationNsg.id
          }
        }
      }
    ]
  }
}

output virtualNetworkId string = virtualNetwork.id
output applicationNsgId string = applicationNsg.id
