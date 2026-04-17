'use client'

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'

export default function LoginPage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800 p-4">
      <Card className="w-full max-w-md">
        <CardHeader className="space-y-1">
          <CardTitle className="text-2xl font-bold text-center">
            Usta App
          </CardTitle>
          <CardDescription className="text-center">
            Telefon raqamingiz bilan kiring
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="phone">Telefon raqam</Label>
            <Input
              id="phone"
              type="tel"
              placeholder="+998 90 123 45 67"
            />
          </div>
          <Button className="w-full" size="lg">
            OTP yuborish
          </Button>
          <div className="text-center text-sm text-muted-foreground">
            Davom etish orqali siz{' '}
            <a href="#" className="underline">
              Foydalanish shartlari
            </a>{' '}
            va{' '}
            <a href="#" className="underline">
              Maxfiylik siyosati
            </a>
            ga rozilik bildirasiz
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
