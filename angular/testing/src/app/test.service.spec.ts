import { TestBed } from '@angular/core/testing';
import { TestService } from './test.service';
import {
  HttpClientTestingModule,
  HttpTestingController,
} from '@angular/common/http/testing';
import { User } from './user';

describe('TestService', () => {
  let service: TestService;
  let httpMock: HttpTestingController;
  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [TestService],
    });
    service = TestBed.inject(TestService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });

  it('should return positive value when both are positive number', () => {
    const result = service.mutliply(2, 1);
    expect(result).toEqual(2);
  });

  it('should return positive value when both are negative number', () => {
    const result = service.mutliply(-2, -1);
    expect(result).toEqual(2);
  });

  it('should return negative value when one of them is a negative number', () => {
    const result = service.mutliply(2, -1);
    expect(result).toEqual(-2);
  });

  it('should return zero when one of the number is 0', () => {
    const result = service.mutliply(2, 0);
    expect(result).toEqual(0);
  });

  it('should return name,username and email related to user 1', () => {
    const id = 1;
    const mockResponse = {
      id: 1,
      name: 'Leanne Graham',
      username: 'Bret',
      email: 'Sincere@april.biz',
    };
    const user: User = {
      id: 0,
      name: '',
      username: '',
      email: '',
    };
    service.getUser(id).subscribe({
      next: (data) => {
        (user.id = data.id),
          (user.name = data.name),
          (user.username = data.username),
          (user.email = data.email);
        expect(user).toEqual(mockResponse);
      },
    });

    const req = httpMock.expectOne(
      'https://jsonplaceholder.typicode.com/users/' + id
    );
    expect(req.request.method).toEqual('GET');
  });
});
